import copy
import importlib.util
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import csv_to_json
import create_ndjson
import create_sqlite
from jsonschema import Draft202012Validator
from validate import make_providers_schema


class ListingScopeTests(unittest.TestCase):
    def test_source_wins_over_csv_and_canonical_values(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'apis.csv'
            source.write_text(
                'slug,offer,chain,listingScope\n'
                'local,!offer:shared,mainnet,all-networks\n'
                'inline,,testnet,all-networks\n'
            )
            listings = csv_to_json.load_listings_from_folder(directory, 'specific-network')
            canonical = {'apis': [{'slug': 'shared', 'offer': 'Plan',
                                   'listingScope': 'all-networks', 'provider': 'Example'}]}
            original = copy.deepcopy(canonical)
            hydrated = csv_to_json.resolve_offers(listings, canonical, 'example')
            self.assertEqual([r['listingScope'] for r in hydrated['apis']],
                             ['specific-network', 'specific-network'])
            self.assertEqual(canonical, original)
            global_rows = csv_to_json.load_listings_from_folder(directory, 'all-networks')
            self.assertTrue(all(r['listingScope'] == 'all-networks'
                                for r in global_rows['apis']))
            columns = csv_to_json.get_column_order(
                [csv_to_json.Category('apis', str(source))], [])
            self.assertNotIn('listingScope', columns['apis'])

    def test_same_offer_and_chain_still_rejects_mixed_scopes(self):
        specific = [{'slug': 'local', 'offer': '!offer:shared', 'chain': ' MAINNET '}]
        global_rows = [{'slug': 'fallback', 'offer': '!offer:shared', 'chain': 'mainnet'}]
        original = copy.deepcopy((specific, global_rows))
        with self.assertRaisesRegex(ValueError, "offer 'shared'.*chain 'mainnet'"):
            csv_to_json.validate_no_offer_reference_conflicts(
                'apis', 'example', specific, global_rows)
        self.assertEqual((specific, global_rows), original)

    def test_other_offers_and_chains_do_not_conflict(self):
        specific = [{'slug': 'local', 'offer': '!offer:shared', 'chain': 'mainnet'}]
        global_rows = [
            {'slug': 'test', 'offer': '!offer:shared', 'chain': 'testnet'},
            {'slug': 'other', 'offer': '!offer:other', 'chain': 'mainnet'},
            {'slug': 'inline', 'offer': 'Plan', 'chain': 'mainnet'},
        ]
        csv_to_json.validate_no_offer_reference_conflicts(
            'apis', 'example', specific, global_rows)

    def test_chainless_listings_still_reject_mixed_scopes(self):
        with self.assertRaisesRegex(ValueError, "offer 'wallet'"):
            csv_to_json.validate_no_offer_reference_conflicts(
                'wallets', 'example',
                [{'slug': 'local', 'offer': '!offer:wallet'}],
                [{'slug': 'global', 'offer': '!offer:wallet'}])

    def test_specific_blank_still_inherits_canonical(self):
        specific = [{'slug': 'local', 'offer': '!offer:shared', 'chain': 'mainnet',
                     'accessPrice': '', 'listingScope': 'specific-network'}]
        result = csv_to_json.resolve_offers({'apis': specific}, {'apis': [
            {'slug': 'shared', 'offer': 'Plan', 'accessPrice': 'Custom'}]}, 'example')
        self.assertEqual(result['apis'][0]['accessPrice'], 'Custom')
        self.assertEqual(result['apis'][0]['slug'], 'local')
        self.assertEqual(result['apis'][0]['listingScope'], 'specific-network')

    def test_schema_and_sqlite_include_scope_in_every_category(self):
        schema = json.loads(Path(__file__).with_name('schema.json').read_text())
        Draft202012Validator.check_schema(schema)
        original = copy.deepcopy(schema)
        canonical_schema = make_providers_schema(schema)
        self.assertEqual(schema, original)
        tables = {t.name: t for t in create_sqlite.build_tables(schema)}
        for value in schema['properties'].values():
            if value.get('type') != 'array':
                continue
            name = value['items']['$ref'].split('/')[-1]
            definition = schema['$defs'][name]
            with self.subTest(category=name):
                self.assertIn('listingScope', definition['required'])
                self.assertNotIn('listingScope', canonical_schema['$defs'][name]['required'])
                validator = Draft202012Validator(definition['properties']['listingScope'])
                self.assertTrue(validator.is_valid('specific-network'))
                self.assertTrue(validator.is_valid('all-networks'))
                self.assertFalse(validator.is_valid('unknown'))
                self.assertFalse(validator.is_valid(None))
                column = next(c for c in tables[name].columns if c.name == 'listingScope')
                self.assertEqual((column.type, column.nullable), ('TEXT', False))

    def test_ndjson_and_sqlite_preserve_both_scopes(self):
        raw = {'apis': [
            {'slug': 'local', 'listingScope': 'specific-network'},
            {'slug': 'global', 'listingScope': 'all-networks'},
        ], 'schemaVersion': '2.1.0', 'columns': {'apis': ['slug']}}
        data = create_ndjson.extract_data(raw)
        serialized = '\n'.join(json.dumps(row) for row in data['apis'])
        rows = list(create_sqlite.stream_ndjson(io.StringIO(serialized)))
        table = create_sqlite.Table('apis', [
            create_sqlite.Column('network', 'TEXT', False),
            create_sqlite.Column('slug', 'TEXT', False),
            create_sqlite.Column('listingScope', 'TEXT', False),
        ])
        for row in rows:
            row['network'] = 'example'
        with sqlite3.connect(':memory:') as connection:
            create_sqlite.init_db(connection, [table])
            create_sqlite.insert_batch(connection, table, rows)
            self.assertEqual(connection.execute(
                'SELECT slug, listingScope FROM apis ORDER BY slug').fetchall(),
                [('global', 'all-networks'), ('local', 'specific-network')])

    def test_network_fetched_agents_get_specific_scope(self):
        # requests is only needed for live fetching, never for this offline test.
        import sys
        from types import SimpleNamespace
        with patch.dict(sys.modules, {'requests': SimpleNamespace()}):
            spec = importlib.util.spec_from_file_location(
                'scope_fetch_agents', Path(__file__).with_name('fetch_agents.py'))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        payload = [{'slug': 'agent', 'listingScope': 'all-networks'}]
        with patch.object(module, 'load_config', return_value={'example': {}}), \
             patch.object(module.os.path, 'exists', return_value=True), \
             patch.object(module, 'load_json', side_effect=[{}, {}]), \
             patch.object(module, 'fetch_agents', return_value=payload), \
             patch.object(module, 'check_schema_validation', return_value=True), \
             patch.object(module, 'save_json') as save:
            module.main()
        self.assertEqual(save.call_args.args[1]['agents'][0]['listingScope'], 'specific-network')
        self.assertEqual(payload[0]['listingScope'], 'all-networks')


if __name__ == '__main__':
    unittest.main()
