# S047 import-graph mechanism smoke

Synthetic public CPU fixture checks the S046 mechanism without a model or competition data:

1. A package imports a local module and imports successfully.
2. The local module is deleted while the tracked import remains.
3. Grep returns exit 0 and actual package import fails with the removed local module.
4. The stale import is fixed; grep returns exit 1 and actual package import succeeds.
5. A deliberately absent third-party dependency fails import but is classified separately because no corresponding local module file exists.

Compile-only validation is intentionally not used as proof of import-graph health.

Result: all assertions passed. Script SHA-256: `c81257270c07e5fedd814092d474afba337184da11fae2643e347bb72c3cd302`. Evidence JSON SHA-256: `fa359fd6411ae9769418ff57ac18b409d22d5c7ec1d4e16b2056093c2aca854d`.
