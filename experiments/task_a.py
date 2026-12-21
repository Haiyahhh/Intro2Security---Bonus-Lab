"""Experiment: Verify Task A (certificates + session initialization).

Follows the WORKFLOW.md convention: accepts the target `src` directory as
argv[1] (defaults to "src") so it can be run against any version or worktree.

Usage:
    python experiments/task_a.py
    python experiments/task_a.py ../ratchet-v1/src
"""

import os
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "src"
sys.path.insert(0, os.path.abspath(src))

from lib import compute_dh, generate_ecdsa, generate_eg, hkdf, sign_with_ecdsa
from messenger import MessengerClient


def run_check(name: str, fn) -> bool:
    try:
        detail = fn()
        suffix = f" -- {detail}" if detail else ""
        print(f"[PASS] {name}{suffix}")
        return True
    except Exception as exc:
        print(f"[FAIL] {name} -- {type(exc).__name__}: {exc}")
        return False


def main() -> int:
    print(f"=== Task A Experiment (src={os.path.abspath(src)}) ===")
    ca = generate_ecdsa()
    gov = generate_eg()

    alice = MessengerClient(ca["public"], gov["public"])
    bob = MessengerClient(ca["public"], gov["public"])
    claire = MessengerClient(ca["public"], gov["public"])

    alice_cert = alice.generate_certificate("alice")
    bob_cert = bob.generate_certificate("bob")
    claire_cert = claire.generate_certificate("claire")

    alice_sig = sign_with_ecdsa(ca["private"], str(alice_cert))
    bob_sig = sign_with_ecdsa(ca["private"], str(bob_cert))
    claire_sig = sign_with_ecdsa(ca["private"], str(claire_cert))

    results = []

    def check_cert_format():
        assert isinstance(alice_cert, dict)
        assert alice_cert.get("username") == "alice"
        assert isinstance(alice_cert.get("public_key"), bytes)
        assert "private" not in alice_cert and "private_key" not in alice_cert
        assert alice._identity["public"] == alice_cert["public_key"]
        return f"public_key={len(alice_cert['public_key'])} bytes, no private key leaked"

    def check_valid_cert_import():
        alice.receive_certificate(bob_cert, bob_sig)
        bob.receive_certificate(alice_cert, alice_sig)
        assert alice.certs["bob"] == bob_cert
        assert bob.certs["alice"] == alice_cert
        return "Alice and Bob verified and stored each other's certificates"

    def check_tampered_cert_rejected():
        bad_cases = [
            ("wrong username", {**claire_cert, "username": "mallory"}, claire_sig),
            ("wrong public_key", {**claire_cert, "public_key": alice_cert["public_key"]}, claire_sig),
            ("forged signature", claire_cert, bob_sig),
            ("missing public_key", {"username": "claire"}, claire_sig),
            ("non-dict cert", "not-a-dict", claire_sig),
        ]
        for label, cert, sig in bad_cases:
            try:
                alice.receive_certificate(cert, sig)
            except ValueError as exc:
                assert str(exc) == "Tampering detected!", f"{label}: got {exc!r}"
            else:
                raise AssertionError(f"{label}: expected ValueError('Tampering detected!')")
        return f"all {len(bad_cases)} invalid cases raised ValueError('Tampering detected!')"

    def check_missing_cert_session_init():
        for role, fn in [
            ("sender", lambda: alice._init_sender_session("claire")),
            ("receiver", lambda: bob._init_receiver_session("claire")),
        ]:
            try:
                fn()
            except ValueError:
                pass
            else:
                raise AssertionError(f"{role} did not raise ValueError for missing cert")
        return "sender and receiver both reject unverified peers"

    def check_session_init_states():
        alice._init_sender_session("bob")
        bob._init_receiver_session("alice")

        a_state = alice.conns["bob"]
        b_state = bob.conns["alice"]

        assert a_state["DHs"]["public"] != alice._identity["public"], "Alice must generate a fresh DHs"
        assert a_state["DHr"] == bob_cert["public_key"]
        assert isinstance(a_state["rk"], bytes) and len(a_state["rk"]) == 32
        assert isinstance(a_state["CKs"], bytes) and len(a_state["CKs"]) == 32
        assert a_state["CKr"] is None

        assert b_state["DHs"] == bob._identity, "Bob must reuse his certificate key pair (Signal 3.3)"
        assert b_state["DHr"] is None
        assert b_state["CKs"] is None and b_state["CKr"] is None
        assert isinstance(b_state["rk"], bytes) and len(b_state["rk"]) == 32

        expected_rk0 = compute_dh(alice._identity["private"], bob_cert["public_key"])
        assert b_state["rk"] == expected_rk0, "Bob's initial rk0 does not match DH(s_A, g^{s_B})"
        return "Alice fresh DHs, Bob cert DHs, rk0 matches on both sides"

    def check_first_ratchet_agreement():
        a_state = alice.conns["bob"]
        b_state = bob.conns["alice"]

        dh_bob = compute_dh(b_state["DHs"]["private"], a_state["DHs"]["public"])
        rk_bob, ckr_bob = hkdf(dh_bob, b_state["rk"], "ratchet")

        assert rk_bob == a_state["rk"], "rk mismatch after Bob's first DH ratchet step"
        assert ckr_bob == a_state["CKs"], "CKr_B does not match CKs_A"
        return f"rk={rk_bob[:8].hex()}... CKs/CKr={ckr_bob[:8].hex()}..."

    def check_fresh_ratchet_key_per_session():
        alice.receive_certificate(claire_cert, claire_sig)
        alice._init_sender_session("claire")
        assert alice.conns["bob"]["DHs"]["public"] != alice.conns["claire"]["DHs"]["public"]
        return "distinct ratchet key pairs created for separate contacts"

    results.append(run_check("1. Certificate format (no private key leak)", check_cert_format))
    results.append(run_check("2. Valid certificate verification & storage", check_valid_cert_import))
    results.append(run_check("3. Tampered/invalid certificates rejected", check_tampered_cert_rejected))
    results.append(run_check("4. Session init rejects missing certificates", check_missing_cert_session_init))
    results.append(run_check("5. Initial sender/receiver session states", check_session_init_states))
    results.append(run_check("6. First DH ratchet key agreement (rk & CKs/CKr)", check_first_ratchet_agreement))
    results.append(run_check("7. Fresh ratchet key per peer session", check_fresh_ratchet_key_per_session))

    passed = sum(results)
    total = len(results)
    print(f"=== Summary: {passed}/{total} checks passed ===")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
