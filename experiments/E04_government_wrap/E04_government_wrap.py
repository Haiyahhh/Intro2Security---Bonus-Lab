# E04: test government wrapper. Alice sends one message; we decrypt it as the government.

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

# sending
decrypted_message = gov_decrypt(gov["private"], alice.send_message("bob", "hello bob") )
print(decrypted_message)