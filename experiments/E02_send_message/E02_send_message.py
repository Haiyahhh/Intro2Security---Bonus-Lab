# E02: test send_message alone. Alice sends one message; we decrypt it as the government.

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
alice.generate_certificate("alice")
bob_cert = bob.generate_certificate("bob")

# alice receive bob's certificate
alice.receive_certificate(bob_cert, sign_with_ecdsa(ca["private"], str(bob_cert)))

# Alice sends
header, ciphertext = alice.send_message("bob", "hello bob")
print("header fields:", sorted(header))