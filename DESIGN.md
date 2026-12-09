# Design

## JWT boundary

`utils/security.py` remains the application's JWT boundary. PyJWT provides the existing `encode` and `decode` operations, while `PyJWTError` replaces the former library-specific exception at the verification boundary. The algorithm remains restricted to HS256 and the secret continues to come from `JWT_SECRET_KEY_FILE` or `JWT_SECRET_KEY`.

The design intentionally rejects DER-encoded public keys as HMAC secrets. This closes the confused-key behavior reproduced against `python-jose 3.5.0` without adding a new key-management API.

## Dependency reduction

`llama-cpp-python` was unused by exact-head source: local Llama requests use the HTTP Ollama endpoint instead. Removing that direct requirement removes `diskcache`, whose affected releases provide no patched version. Replacing `python-jose` also removes its unused `ecdsa` and `rsa` dependency path.

## Historical exposure

Two PEM EC private keys exist in historical commit `518bf553f68466c16864cd71943f7cd164de76dc` but are absent from the current head. No source-only design can rotate those keys or erase published history. Rotation and any authorized history purge remain explicit follow-up work.
