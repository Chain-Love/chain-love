# Wiki publication patch for DBIP #4065

GitHub Wiki pages live in the separate `chain-love.wiki.git` repository. A pull request against the main repository does not update the live Wiki.

[`4065-listing-scope.patch`](4065-listing-scope.patch) contains the matching changes for:

- **Style Guide:** global Enterprise exception and scope-specific evidence rules.
- **APIs:** network applicability, capability claims and validation policy.
- **Common Columns:** Enterprise classification versus provider-defined plan names.
- **References Syntax:** canonical overrides versus global/specific listing conflicts.

The patch is based on Wiki commit `a5135d19bef564d2115d84c0ed95d15daf3b6278`. It follows the [accepted amendments](https://github.com/Chain-Love/chain-love/issues/4065#issuecomment-7284360237), not the original blanket EVM RPC ban. The repository instructions are updated directly in this documentation PR; the Wiki changes remain pending publication.

## Publish after review

After the documentation PR is merged, a maintainer can run these commands from the main repository checkout:

```sh
git clone https://github.com/Chain-Love/chain-love.wiki.git chain-love-wiki
git -C chain-love-wiki apply --check ../docs/wiki/4065-listing-scope.patch
git -C chain-love-wiki apply ../docs/wiki/4065-listing-scope.patch
git -C chain-love-wiki diff --check
git -C chain-love-wiki diff
```

Review the result, then commit and push in the Wiki checkout to publish. If the check fails because the Wiki has changed, reconcile the affected sections against the latest pages before publishing; do not overwrite unrelated edits.

Publishing these pages records the policy. It does not complete the separate data migrations, converter/validation or UI work described by #4065.
