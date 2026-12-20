# E02: test receive_message alone. Alice sends one message; then bob decrypt it.

import sys, os
sys.path.insert(0, os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "src"))

from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa, compute_dh, hmac_to_aes_key, decrypt_with_gcm, gov_encryption_data_str

# create a government
ca, gov = generate_ecdsa(), generate_eg()

# declare 2 clients
alice = MessengerClient(ca["public"], gov["public"])
bob = MessengerClient(ca["public"], gov["public"])

# generate long-term certificate for the alice and bob
alice_cert = alice.generate_certificate("alice")
bob_cert = bob.generate_certificate("bob")

# certificate trade
alice.receive_certificate(bob_cert, sign_with_ecdsa(ca["private"], str(bob_cert)))
bob.receive_certificate(alice_cert, sign_with_ecdsa(ca["private"], str(alice_cert)))

# sending
plaintext = bob.receive_message("alice", alice.send_message("bob", "hello bob"))
print(plaintext)