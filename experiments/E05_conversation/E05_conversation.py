# E05: test if the code can hold a conversation.
import sys, os
sys.path.insert(0, os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "src"))

from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa, compute_dh, hmac_to_aes_key, decrypt_with_gcm, gov_encryption_data_str

# create a government
ca, gov = generate_ecdsa(), generate_eg()

def gov_decrypt(secret, header_ct_tuple):
    header, ciphertext = header_ct_tuple
    # Ensure headers have "v_gov", "c_gov", and "iv_gov" field present to allow the gov to decrypt
    if "v_gov" not in header or "c_gov" not in header or "iv_gov" not in header:
        raise ValueError("Header must have the fields 'v_gov', 'c_gov', and 'iv_gov'")
    gov_key = compute_dh(secret, header["v_gov"])
    gov_key = hmac_to_aes_key(gov_key, gov_encryption_data_str)
    master_key = decrypt_with_gcm(gov_key, header["c_gov"], header["iv_gov"], decode_bytes=False)
    plaintext = decrypt_with_gcm(master_key, ciphertext, header["receiver_iv"], str(header))
    return plaintext

# declare 2 clients
alice = MessengerClient(ca["public"], gov["public"])
bob = MessengerClient(ca["public"], gov["public"])

# generate long-term certificate for the alice and bob
alice_cert = alice.generate_certificate("alice")
bob_cert = bob.generate_certificate("bob")

# certificate trade
alice.receive_certificate(bob_cert, sign_with_ecdsa(ca["private"], str(bob_cert)))
bob.receive_certificate(alice_cert, sign_with_ecdsa(ca["private"], str(alice_cert)))

# # sending
# plaintext1 = bob.receive_message("alice", alice.send_message("bob", "hello bob"))
# plaintext2 = alice.receive_message("bob", bob.send_message("alice", "hello alice"))
# plaintext3 = bob.receive_message("alice", alice.send_message("bob", "how are you?"))
# plaintext4 = alice.receive_message("bob", bob.send_message("alice", "I'm fine, thank you, and you?"))

# print(plaintext1)
# print(plaintext2)
# print(plaintext3)
# print(plaintext4)

message_from_alice = "Hello, Bob"
ciphertext_from_alice = alice.send_message("bob", message_from_alice)
plaintext_from_alice = bob.receive_message("alice", ciphertext_from_alice)
print(plaintext_from_alice == message_from_alice)

# Ensure Alice can receive Bob's 1st message
message_from_bob_1 = "Hello, Alice"
ciphertext_from_bob_1 = bob.send_message("alice", message_from_bob_1)
plaintext_from_bob_1 = alice.receive_message("bob", ciphertext_from_bob_1)
print(plaintext_from_bob_1 == message_from_bob_1)

# Ensure Alice can receive Bob's 2nd message
message_from_bob_2 = "Meet for lunch?"
ciphertext_from_bob_2 = bob.send_message("alice", message_from_bob_2)
plaintext_from_bob_2 = alice.receive_message("bob", ciphertext_from_bob_2)
print(plaintext_from_bob_2 == message_from_bob_2)