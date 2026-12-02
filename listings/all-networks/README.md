# All-networks listings

Category CSVs in this folder are merged into every network output.

For chain-aware categories such as APIs, the converter expands a global row once per populated `chain` value collected from the network's listings. Global placement also applies to future network folders when they have populated chains; it is not an allowlist of supported deployments.

## Placement policy

This policy follows the [accepted amendments to DBIP #4065](https://github.com/Chain-Love/chain-love/issues/4065#issuecomment-7284360237), rather than the original proposal's blanket ban on global EVM RPC offers.

| Offer | Listing placement | Evidence |
| --- | --- | --- |
| Genuinely chain-agnostic product or service | `listings/all-networks/<category>.csv` | Verify that the offer exists and is independent of the target network. |
| General Enterprise custom-service proposal | `listings/all-networks/<category>.csv` | Verify the provider's Enterprise offering. Explicit documentation of every network is not required for global placement. |
| Network-limited non-Enterprise product or plan | `listings/specific-networks/<network>/<category>.csv` | Verify each exact network/chain pair in first-party provider sources. |

Keep the canonical offer in `references/offers/<category>.csv`, even if it is available on only one network. Reference it from listings using `!offer:<slug>`.

The Enterprise exception applies to a general custom-service proposal. It does not establish support for a particular network-specific product or deployment. Use `planType=Enterprise` for the pricing classification and `planName` for a distinct provider-defined name, such as Business, Private or Semita. A name without the word "Enterprise" can still belong to that classification; a slug alone is not evidence for it.

For network-limited non-Enterprise offers, EVM compatibility, an existing database row or a generic sales page is insufficient evidence of a documented deployment. Leave unverified pairs unlisted. Verify every added link and keep technical claims source-backed under either placement policy.

## Meaning of a global Enterprise proposal

A global Enterprise listing is an individual proposal to discuss with the provider. Its presence in a network output does not establish:

- an existing native RPC endpoint or an already deployed integration for that network;
- a particular archive depth, method allowlist, throughput, price or SLA on that network;
- identical technical capabilities across every expanded network and chain.

Global placement is not a reason to invent network-specific values, relabel an EVM API as a native API for another network, or treat inherited canonical fields as newly verified network capabilities. Consumers should distinguish a general Enterprise proposal from a confirmed network deployment.

## One listing per general proposal

Use one global listing per general Enterprise product/plan. Do not retain network-specific copies of that same proposal after moving it here. Distinct products or commercial terms must not be collapsed merely because they share a provider or `planType`.

[PR #6053](https://github.com/Chain-Love/chain-love/pull/6053) consolidated 17 RPC pairs whose canonical fields matched apart from identifiers and Archive/Pruned history. It kept the Archive canonical row as the representative, replaced the selected network copies with global proposals and retired their old identifiers. Their network-specific overrides were intentionally removed. This migration did not verify native support or archive coverage for every network.

That migration left pairs with different prices, limits, security terms or SLAs separate. It also kept separate products, such as NodeReal Semita indexed data and RPC. Further consolidation requires an explicit decision about any differing terms; do not silently discard them.

## Inheritance and conflicts

A listing overrides its referenced canonical offer: blank cells inherit, and non-blank cells replace canonical values. JSON lists are replaced in full.

A network-specific listing does not override a global listing. The current converter rejects the same `!offer:<slug>` and `chain` combination in both scopes. For a general proposal, remove the redundant network row and review the overrides being removed; do not bypass the guard or copy network-specific values into a global offer.

## Validation and implementation status

Validation must respect the Enterprise exception. A blanket rejection of global `apiType=RPC` plus `technology=EVM JSON-RPC` offers, or a hardcoded non-EVM blacklist, is not the approach accepted in #4065.

The issue was accepted as amended and closed to record the decision, not to certify full implementation. Data migrations, converter/validation changes and UI treatment need their own review and verification. This documentation describes the policy; it does not introduce a new schema field, scoped-global allowlist or validation guard.
