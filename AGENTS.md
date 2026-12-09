# Agent Instructions

## Scope

These instructions apply to the AgentX Foundry repository. Keep security changes minimal, evidence-based, and covered by executable tests.

## Security invariants

- Use PyJWT for application JWTs; do not reintroduce `python-jose` or its `ecdsa` dependency.
- HS256 keys must be dedicated symmetric secrets loaded from approved environment or file configuration. Public asymmetric keys are not valid HMAC secrets.
- Do not reintroduce `llama-cpp-python` or `diskcache` without a new security review and a demonstrated runtime requirement.
- Never commit private keys or live credentials. Material already exposed in history requires rotation; a local deletion does not revoke it.

## Validation

Run `python -m unittest tests.test_jwt_security -v` for JWT changes and `python -m unittest discover -s tests -v` for the unit suite. Audit resolved requirements with `pip-audit` before completing dependency changes.

Update all six project records when changing the repository: `AGENTS.md`, `REQUIREMENTS.md`, `DESIGN.md`, `TECHNICAL.md`, `CHANGELOG.md`, and `TODO.md`.
