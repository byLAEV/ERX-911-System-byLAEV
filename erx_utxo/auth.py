"""Institutional Ed25519 authorization with mandatory persistent replay protection."""
from __future__ import annotations

import base64
import json
import sqlite3
import time
from dataclasses import dataclass
from typing import Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .jti_registry import ReplayDetected


def canonical_claims(claims: dict) -> bytes:
    # Reject NaN/Infinity: they are not interoperable JSON values.
    return json.dumps(
        claims, sort_keys=True, separators=(",", ":"),
        ensure_ascii=False, allow_nan=False,
    ).encode("utf-8")


@dataclass(frozen=True)
class Ed25519AuthorizationVerifier:
    """Verify grants and consume every issuer/JTI in a durable replay domain.

    A verifier without a replay registry is rejected by default. The explicit
    unsafe flag exists solely for isolated unit tests and must never be used by
    an application or deployment configuration.
    """
    trust_roots: Mapping[str, bytes]
    clock_skew_seconds: int = 30
    replay_registry: object | None = None
    allow_unsafe_no_replay_registry: bool = False

    def __post_init__(self) -> None:
        if type(self.clock_skew_seconds) is not int or self.clock_skew_seconds < 0:
            raise ValueError("clock_skew_seconds must be a non-negative integer")
        if not isinstance(self.trust_roots, Mapping) or not self.trust_roots:
            raise ValueError("at least one institutional trust root is required")
        if self.replay_registry is None and not self.allow_unsafe_no_replay_registry:
            raise ValueError("persistent JTI replay registry is mandatory")
        if self.replay_registry is not None and not callable(
            getattr(self.replay_registry, "consume", None)
        ):
            raise ValueError("replay_registry must provide consume()")

    def verify(
        self, token: dict, *, action: str, subject: str, resource: str,
        idempotency_key: str | None = None,
    ) -> bool:
        if not isinstance(token, dict) or set(token) != {"issuer", "claims", "signature"}:
            return False
        try:
            issuer = token["issuer"]
            claims = token["claims"]
            if not isinstance(issuer, str) or not issuer or not isinstance(claims, dict):
                return False
            if set(claims) != {
                "issuer", "subject", "action", "resource",
                "issued_at", "expires_at", "jti",
            }:
                return False
            public_bytes = self.trust_roots.get(issuer)
            if not isinstance(public_bytes, bytes) or len(public_bytes) != 32:
                return False
            signature = base64.b64decode(token["signature"], validate=True)
            if len(signature) != 64:
                return False

            now = int(time.time())
            issued_at, expires_at = claims["issued_at"], claims["expires_at"]
            if type(issued_at) is not int or type(expires_at) is not int:
                return False
            if issued_at > now + self.clock_skew_seconds:
                return False
            if expires_at <= now or expires_at <= issued_at:
                return False
            if claims["issuer"] != issuer or claims["subject"] != subject:
                return False
            if claims["action"] != action or claims["resource"] != resource:
                return False
            jti = claims["jti"]
            if not isinstance(jti, str) or not jti or len(jti) > 256:
                return False
            if not all(isinstance(claims[k], str) and claims[k] for k in
                       ("issuer", "subject", "action", "resource")):
                return False

            Ed25519PublicKey.from_public_bytes(public_bytes).verify(
                signature, canonical_claims(claims)
            )
            # Registry failure is fail-closed. No authorization is returned
            # unless the persistent single-use JTI has been consumed.
            if self.replay_registry is None:
                # Explicitly unsafe unit-test fixtures only; production
                # construction cannot reach this branch by default.
                return self.allow_unsafe_no_replay_registry
            self.replay_registry.consume(
                issuer, jti, claims, idempotency_key=idempotency_key
            )
            return True
        except (ReplayDetected, sqlite3.Error, OSError):
            return False
        except (KeyError, TypeError, ValueError, InvalidSignature, UnicodeError):
            return False
