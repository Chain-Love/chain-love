# Listings

This directory contains listing instances in the `provider -> offer -> listing` model.

- `specific-networks/`: documented network/chain deployments of network-limited offers.
- `all-networks/`: genuinely chain-agnostic offers and general Enterprise custom-service proposals shown globally under the [global listing policy](all-networks/README.md).

Global Enterprise placement means that users can discuss an individual proposal with the provider. It does not confirm a working endpoint, archive depth or identical technical capabilities on every network. Network-limited non-Enterprise offers require first-party evidence for each listed network/chain pair.

Canonical offers stay in `references/offers/<category>.csv`; listings reference them through `!offer:<slug>`. See the [accepted amendments to DBIP #4065](https://github.com/Chain-Love/chain-love/issues/4065#issuecomment-7284360237).

## Adding a new network

A complete new network contribution includes:

1. A new folder under `specific-networks/<network>/` with the category CSV files.
2. **Chain logo PNG files** inside that folder — one per unique `chain` value used in
   the CSVs (e.g. `mainnet.png`, `testnet.png`). Transparent background required.

See [`specific-networks/README.md`](specific-networks/README.md) for the full image spec.
