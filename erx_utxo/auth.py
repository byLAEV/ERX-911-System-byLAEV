"""Institutional Ed25519 authorization tokens for ERX state transitions.

Tokens are compact JSON envelopes containing signed, canonical claims. Trust
roots are configured by the deploying institution; this module ships no keys.
"""
from __future__ import annotations

import base64
import json
import time
from dataclasses import dataclass
from typing import Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .jti_registry import ReplayDetected


def canonical_claims(claims: dict) -> bytes:
    return json.dumps(claims, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


@dataclass(frozen=True)
class Ed25519AuthorizationVerifier:
    """Verify grants and optionally consume each issuer/JTI exactly once."""
    trust_roots: Mapping[str, bytes]
    clock_skew_seconds: int = 30
    replay_registry: object | None = None

    def verify(self, token: dict, *, action: str, subject: str, resource: str, idempotency_key: str | None = None) -> bool:
        if not isinstance(token, dict):
            return False
        try:
            issuer = token["issuer"]
            claims = token["claims"]
            signature = base64.b64decode(token["signature"], validate=True)
            public_bytes = self.trust_roots[issuer]
            if not isinstance(issuer, str) or not isinstance(claims, dict):
                return False
            if set(claims) != {"issuer", "subject", "action", "resource",
                               "issued_at", "expires_at", "jti"}:
                return False
            now = int(time.time())
            if claims["issuer"] != issuer or claims["subject"] != subject:
                return False
            if claims["action"] != action or claims["resource"] != resource:
                return False
            if type(claims["issued_at"]) is not int or type(claims["expires_at"]) is not int:
                return False
            if claims["issued_at"] > now + self.clock_skew_seconds:
                return False
            if claims["expires_at"] <= now or claims["expires_at"] <= claims["issued_at"]:
                return False
            if not isinstance(claims["jti"], str) or not claims["jti"]:
                return False
            Ed25519PublicKey.from_public_bytes(public_bytes).verify(
                signature, canonical_claims(claims)
            )
            if self.replay_registry is not None:
                self.replay_registry.consume(issuer, claims["jti"], claims, idempotency_key=idempotency_key)
            return True
        except ReplayDetected:
            return False
        except (KeyError, TypeError, ValueError, InvalidSignature):
            return False
