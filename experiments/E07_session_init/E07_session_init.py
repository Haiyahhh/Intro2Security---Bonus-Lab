# E07: test _init_sender_session and _init_receiver_session key agreement.

import sys, os
sys.path.insert(0, os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "src"))

from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa, compute_dh, hkdf

ca, gov = generate_ecdsa(), generate_eg()
alice = MessengerClient(ca["public"], gov["public"])
bob = MessengerClient(ca["public"], gov["public"])

alice_cert = alice.generate_certificate("alice")
bob_cert = bob.generate_certificate("bob")
alice.receive_certificate(bob_cert, sign_with_ecdsa(ca["private"], str(bob_cert)))
bob.receive_certificate(alice_cert, sign_with_ecdsa(ca["private"], str(alice_cert)))

alice._init_sender_session("bob")
bob._init_receiver_session("alice")
a_conn, b_conn = alice.conns["bob"], bob.conns["alice"]

print("alice fresh DHs:", a_conn["DHs"]["public"] != alice._identity["public"])
print("bob reuses cert DHs:", b_conn["DHs"] == bob._identity)
print("bob initial DHr is None:", b_conn["DHr"] is None)

dh_bob = compute_dh(b_conn["DHs"]["private"], a_conn["DHs"]["public"])
rk_bob, ckr_bob = hkdf(dh_bob, b_conn["RK"], "ratchet")
print("RK matches:", rk_bob == a_conn["RK"])
print("CKs/CKr matches:", ckr_bob == a_conn["CKs"])
