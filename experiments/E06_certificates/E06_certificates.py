# E06: test generate_certificate and receive_certificate (valid + tampered).

import sys, os
sys.path.insert(0, os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "src"))

from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa

ca, gov = generate_ecdsa(), generate_eg()
alice = MessengerClient(ca["public"], gov["public"])
bob = MessengerClient(ca["public"], gov["public"])

bob_cert = bob.generate_certificate("bob")
bob_sig = sign_with_ecdsa(ca["private"], str(bob_cert))
print("cert fields:", sorted(bob_cert))
print("has private key:", "private" in bob_cert or "private_key" in bob_cert)

alice.receive_certificate(bob_cert, bob_sig)
print("stored bob cert:", "bob" in alice.certs)

tampered = {**bob_cert, "username": "mallory"}
try:
    alice.receive_certificate(tampered, bob_sig)
    print("tampered cert: ACCEPTED (BUG)")
except ValueError as e:
    print("tampered cert rejected:", e)
    assert str(e) == "Tampering detected!", f"expected 'Tampering detected!', got {str(e)!r}"
