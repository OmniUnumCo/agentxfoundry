"""Regression tests for JWT key handling and application token behavior."""

from __future__ import annotations

import os
import tempfile
import unittest

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials


class TestJWTSecurity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp_dir = tempfile.TemporaryDirectory()
        os.environ["ENCRYPTION_KEY_FILE"] = os.path.join(
            cls.temp_dir.name, "encryption_key"
        )
        os.environ["JWT_SECRET_KEY"] = "unit-test-only-secret-with-sufficient-entropy"
        from utils import security

        cls.security = security

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp_dir.cleanup()

    def test_der_public_key_is_rejected_as_hs256_secret(self) -> None:
        private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        der_public_key = private_key.public_key().public_bytes(
            serialization.Encoding.DER,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        original_secret = self.security.SECRET_KEY
        try:
            self.security.SECRET_KEY = der_public_key
            with self.assertRaises(Exception):
                self.security.create_access_token({"sub": "attacker"})
        finally:
            self.security.SECRET_KEY = original_secret

    def test_access_token_round_trip(self) -> None:
        token = self.security.create_access_token({"sub": "operator"})
        credentials = HTTPAuthorizationCredentials(scheme="Bearer", credentials=token)
        token_data = self.security.verify_token(credentials)
        self.assertEqual(token_data.username, "operator")

    def test_invalid_token_is_rejected(self) -> None:
        credentials = HTTPAuthorizationCredentials(
            scheme="Bearer", credentials="not-a-valid-jwt"
        )
        with self.assertRaises(HTTPException) as context:
            self.security.verify_token(credentials)
        self.assertEqual(context.exception.status_code, 401)


if __name__ == "__main__":
    unittest.main()
