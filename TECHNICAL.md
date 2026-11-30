# Technical Notes

## Verified baseline

- Repository: `OmniUnumCo/agentxfoundry`
- Exact head: `8296a083e8825c3ad7045c04eb76e5c04f0f6b99`
- Live GitHub open-alert counts: Dependabot 0, code scanning 0, secret scanning 0.
- Independent `pip-audit` resolution: critical `python-jose` GHSA-3qf3-8w2g-rqmx, high `ecdsa` GHSA-wj6h-64fc-37mp, and medium `diskcache` GHSA-w8v5-vhqr-4h9v.
- `python-jose 3.5.0` and `ecdsa 0.19.2` were reached through the direct JWT requirement; `diskcache 5.6.3` was reached through `llama-cpp-python`.

## Implementation

- Replace `python-jose[cryptography]>=3.3.0` with `PyJWT>=2.10.1,<3.0.0`.
- Replace `from jose import JWTError, jwt` with PyJWT imports and catch `PyJWTError`.
- Remove unused `llama-cpp-python>=0.2.0`.
- Add `tests/test_jwt_security.py` for adversarial key rejection, token round-trip, and malformed-token handling.

## Validation commands

```bash
python -m unittest tests.test_jwt_security -v
python -m unittest discover -s tests -v
pip-audit --requirement requirements.txt --format json
semgrep scan --metrics=off --config p/python --config p/owasp-top-ten .
gitleaks git --redact=100 .
```

The test environment must provide the small runtime dependencies imported by `utils.security`: FastAPI, cryptography, passlib, bcrypt, and the selected JWT library. Full dependency resolution is audited separately to avoid conflating scanner results with unit-test setup.

## Local validation result

The remediated requirement set resolved PyJWT 2.15.1 and 284 total packages with zero `pip-audit` findings. The adversarial JWT test failed against the original `python-jose 3.5.0` baseline and passed after replacement. All 34 unit tests passed. The phase-1 script exited 0, but its mission task reported a local LLM connection error; that script is not recorded as successful external integration validation.

Repository-local negations in `.gitignore` keep all six required project records trackable when a user's global ignore file excludes `AGENTS.md` or `REQUIREMENTS.md`.
