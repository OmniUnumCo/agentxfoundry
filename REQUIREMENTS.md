# Requirements

## Security remediation requirements

1. Application JWT signing and verification must use a maintained library that rejects asymmetric public keys as HS256 secrets.
2. Existing HS256 token creation, subject extraction, expiration, and invalid-token rejection behavior must remain intact.
3. The dependency graph must not include vulnerable `python-jose`, `ecdsa`, or `diskcache` packages when no patched release is available.
4. `llama-cpp-python` must remain absent unless source code actually requires it and its transitive risk is separately accepted or remediated.
5. No secret values may be added to tests, documentation, or reports.
6. Historical private keys must be tracked for rotation until owners confirm replacement; removing files from the current tree alone is insufficient.

## Acceptance criteria

- The DER-public-key HS256 regression test fails with `python-jose 3.5.0` and passes after remediation.
- JWT round-trip and malformed-token tests pass.
- The repository unit tests pass.
- A fresh requirements resolution and `pip-audit` run report zero known vulnerabilities.
- Source and history scanning results, including residual historical exposure, are documented without secret contents.
