# Listings

This directory contains listing instances in the `provider -> offer -> listing` model.

- `specific-networks/`: documented network/chain deployments of network-limited offers.
- `all-networks/`: genuinely chain-agnostic offers and general Enterprise custom-service proposals shown globally under the Wiki [placement policy](https://github.com/Chain-Love/chain-love/wiki/Style-Guide#global-and-network-specific-placement).

Canonical offers stay in `references/offers/<category>.csv`; listings reference them through `!offer:<slug>`. The Wiki defines applicability, evidence requirements and consolidation criteria.

## Adding a new network

A complete new network contribution includes:

1. A new folder under `specific-networks/<network>/` with the category CSV files.
2. **Chain logo PNG files** inside that folder — one per unique `chain` value used in
   the CSVs (e.g. `mainnet.png`, `testnet.png`). Transparent background required.

See [`specific-networks/README.md`](specific-networks/README.md) for the full image spec.
