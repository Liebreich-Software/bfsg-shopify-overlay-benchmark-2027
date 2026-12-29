#!/usr/bin/env python3
"""Standalone offline Ed25519 verifier for Liebreich Software benchmark datasets.

Implements the `liebreich-attestation-v1` signing specification:
1. Strip top-level keys `"proof"` and `"cached"`.
2. Canonicalize recursively: sort dict keys lexicographically, normalize finite
   whole-number floats (e.g. `0.0` -> `0`) to match ECMAScript `JSON.stringify`,
   reject NaN/Infinity, serialize compact UTF-8 (`separators=(",", ":")`).
3. Compute `payloadSha256 = sha256(canonical_bytes).hexdigest()`.
4. Construct UTF-8 signing input:
       f"liebreich-attestation-v1\\n{kid}\\n{issuedAtIso}\\n{payloadSha256}"
5. Verify the base64url-encoded 64-byte Ed25519 signature against the matching JWK.

Usage:
    python3 verify_ed25519.py
    python3 verify_ed25519.py --self-test
    python3 verify_ed25519.py --data data/top-100-shopify-shops-bfsg-overlay-2027.json --jwks jwks.json
    python3 verify_ed25519.py --jwks-url https://liebreichsoftware.com/.well-known/jwks.json

Requires only Python 3.9+ and `cryptography` (`pip install cryptography`).
"""

from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import hmac
import json
import math
import sys
import urllib.request
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

DOMAIN_PREFIX = "liebreich-attestation-v1"
EXCLUDED_KEYS = frozenset({"proof", "cached"})
DEFAULT_DATA = Path(__file__).resolve().parent / "data" / "top-100-shopify-shops-bfsg-overlay-2027.json"
DEFAULT_JWKS = Path(__file__).resolve().parent / "jwks.json"


def b64u_decode(text: str) -> bytes:
    if not isinstance(text, str) or not text:
        raise ValueError("empty_base64url")
    allowed = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_=")
    if any(ch not in allowed for ch in text):
        raise ValueError("invalid_base64url_chars")
    pad = "=" * ((4 - len(text) % 4) % 4)
    return base64.urlsafe_b64decode(text + pad)


def canonicalize(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("non_finite_float")
        if value == 0.0:
            return 0
        if value.is_integer() and abs(value) <= 9007199254740991:
            return int(value)
        return value
    if isinstance(value, dict):
        return {str(k): canonicalize(v) for k, v in sorted(value.items(), key=lambda kv: str(kv[0]))}
    if isinstance(value, (list, tuple)):
        return [canonicalize(item) for item in value]
    raise TypeError(f"unsupported_type:{type(value).__name__}")


def compute_payload_sha256(doc: dict[str, Any]) -> str:
    stripped = {k: v for k, v in doc.items() if k not in EXCLUDED_KEYS}
    raw = json.dumps(
        canonicalize(stripped),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_document(doc: dict[str, Any], jwks: dict[str, Any]) -> dict[str, Any]:
    proof = doc.get("proof")
    if not isinstance(proof, dict):
        return {"valid": False, "status": "MISSING_PROOF"}
    if proof.get("alg") != "Ed25519":
        return {"valid": False, "status": "UNSUPPORTED_ALG"}

    kid = proof.get("kid")
    issued_at = proof.get("issuedAtIso")
    expected_sha = proof.get("payloadSha256")
    sig_b64u = proof.get("signatureB64u")
    if not all(isinstance(v, str) and v for v in (kid, issued_at, expected_sha, sig_b64u)):
        return {"valid": False, "status": "MALFORMED_PROOF"}

    computed_sha = compute_payload_sha256(doc)
    hash_match = hmac.compare_digest(computed_sha, expected_sha)

    key_map: dict[str, Ed25519PublicKey] = {}
    for entry in jwks.get("keys", []):
        if isinstance(entry, dict) and entry.get("kty") == "OKP" and entry.get("crv") == "Ed25519":
            raw_x = b64u_decode(entry["x"])
            if len(raw_x) == 32 and entry.get("kid"):
                key_map[entry["kid"]] = Ed25519PublicKey.from_public_bytes(raw_x)

    pub = key_map.get(kid)
    if pub is None:
        return {"valid": False, "status": "UNKNOWN_KEY", "kid": kid}

    try:
        sig_bytes = b64u_decode(sig_b64u)
        if len(sig_bytes) != 64:
            raise ValueError("bad_sig_len")
    except ValueError:
        return {"valid": False, "status": "TAMPERED", "reason": "invalid_signature_encoding"}

    sig_input = f"{DOMAIN_PREFIX}\n{kid}\n{issued_at}\n{computed_sha}".encode("utf-8")
    try:
        pub.verify(sig_bytes, sig_input)
        sig_valid = True
    except InvalidSignature:
        sig_valid = False

    if hash_match and sig_valid:
        return {
            "valid": True,
            "status": "VALID",
            "kid": kid,
            "issuedAtIso": issued_at,
            "payloadSha256": computed_sha,
        }
    return {
        "valid": False,
        "status": "TAMPERED",
        "reason": "payload_hash_mismatch" if not hash_match else "invalid_signature",
        "expectedPayloadSha256": expected_sha,
        "computedPayloadSha256": computed_sha,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Ed25519 attestation for Liebreich benchmark JSON.")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--jwks", type=Path, default=DEFAULT_JWKS)
    parser.add_argument("--jwks-url", type=str, default=None, help="Fetch live JWKS instead of local file")
    parser.add_argument("--self-test", action="store_true", help="Also verify a tampered copy fails closed")
    args = parser.parse_args()

    doc = json.loads(args.data.read_text(encoding="utf-8"))
    if args.jwks_url:
        with urllib.request.urlopen(args.jwks_url, timeout=15) as resp:
            jwks = json.loads(resp.read().decode("utf-8"))
    else:
        jwks = json.loads(args.jwks.read_text(encoding="utf-8"))

    res = verify_document(doc, jwks)
    print(f"Dataset verification: {json.dumps(res, ensure_ascii=False)}")
    if not res.get("valid"):
        return 1

    if args.self_test:
        tampered = copy.deepcopy(doc)
        tampered["entries"][0]["bfsg_score_ssr_auto"] = 100
        t_res = verify_document(tampered, jwks)
        print(f"Tamper self-test    : {json.dumps(t_res, ensure_ascii=False)}")
        if t_res.get("valid") or t_res.get("status") != "TAMPERED":
            print("FAIL: Tampered document was not rejected!", file=sys.stderr)
            return 2
        print("SELF-TEST PASS: Valid signature accepted, 1-field tamper rejected.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
