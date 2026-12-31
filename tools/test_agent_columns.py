import json
from pathlib import Path
import unittest

import csv_to_json


class AgentColumnTests(unittest.TestCase):
    def test_agent_columns_cover_schema_and_have_metadata(self):
        tools = Path(__file__).resolve().parent
        schema = json.loads((tools / "schema.json").read_text(encoding="utf-8"))
        metadata = csv_to_json.load_json_file(str(tools.parent / "meta" / "columns.json"))
        columns = csv_to_json.get_column_order([], [])["agents"]

        # Unlike CSV categories, agents have a manually maintained column order.
        fields = set(schema["$defs"]["agents"]["properties"])
        fields.discard(csv_to_json.LISTING_SCOPE_FIELD)
        self.assertCountEqual(columns, fields)
        for key in columns:
            with self.subTest(column=key):
                self.assertEqual(metadata[key]["key"], key)
