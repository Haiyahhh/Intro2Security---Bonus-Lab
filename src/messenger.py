###############################################################################
# CS 255
# 1/12/25
# 
# messenger.py
# ______________
# Please implement the functions below according to the assignment spec
###############################################################################
from lib import (
    gen_random_salt,
    generate_eg,
    compute_dh,
    verify_with_ecdsa,
    hmac_to_aes_key,
    hmac_to_hmac_key,
    hkdf,
    encrypt_with_gcm,
    decrypt_with_gcm,
    gov_encryption_data_str
)

class MessengerClient:
    def __init__(self, cert_authority_public_key: bytes, gov_public_key: bytes):
        """
        The certificate authority DSA public key is used to
        verify the authenticity and integrity of certificates
        of other users (see handout and receive_certificate)
        """
        # Feel free to store data as needed in the objects below
        # and modify their structure as you see fit.
        self.ca_public_key = cert_authority_public_key
        self.gov_public_key = gov_public_key
        self.conns = {}  # data for each active connection
        self.certs = {}  # certificates of other users
        self._identity = None

    def kdf_ck(ck: bytes) -> tuple[bytes, bytes]:
        """
        Derive the next chain key and message key from the current chain key.

        Inputs:
            ck: Current chain key (32 bytes)
        
        Returns:
            (next_ck, mk): tuple of next chain key and message key (both 32 bytes)
        """
        if ck is None or len(ck) != 32:
            raise ValueError("Invalid chain key")
        mk = hmac_to_aes_key(ck, "1")
        next_ck = hmac_to_hmac_key(ck, "2")
        return next_ck, mk

    def kdf_rk(rk: bytes, dh_output: bytes) -> tuple[bytes, bytes]:
        new_rk, chain_key = hkdf(dh_output, rk, "ratchet")
        return new_rk, chain_key

    def generate_certificate(self, username: str) -> dict:
        """
        Generate a certificate to be stored with the certificate authority.
        The certificate must contain the field "username".

        Inputs:
            username: str

        Returns:
            certificate: dict
        """
        
        # Generate a El Gamal key pair
        pair = generate_eg()
        self._identity = pair

        # Return the certificate that's a dictionary contains the username and the public key
        certificate = {"username": username, "public_key": pair["public"]}
        return certificate


    def receive_certificate(self, certificate: dict, signature: bytes) -> None:
        """
        Receive and store another user's certificate.

        Inputs:
            certificate: dict
            signature: bytes

        Returns:
            None
        """
        
        # Check if:
        # 1. the certificate is a dictionary
        # 2. the certificate includes a name
        # 3. the certificate includes a public key
        if not isinstance(certificate, dict) or "username" not in certificate or "public_key" not in certificate:
            raise ValueError("Tampering detected!")
        
        # verify if this certificate is legit (meaning it is signed by a trusted CA)
        if not verify_with_ecdsa(self.ca_public_key, str(certificate), signature):
            raise ValueError("Tampering detected!")
        
        self.certs[certificate["username"]] = certificate        

    def _init_sender_session(self, name: str) -> None:
        if name not in self.certs:
            raise ValueError(f"Missing certificate for {name}")
        
        # DH receiver = public key of the receiver
        dhr = self.certs[name]["public_key"]
        
        # Compute the Sender's first root chain key using the Sender's private key and the Receiver's public key
        rk0 = compute_dh(self._identity["private"], dhr)
        
        # Generate a new pair of DH Ratchet keys
        dhs = generate_eg()
        
        # Generate the input to the Root KDF
        dh_out = compute_dh(dhs["private"], dhr)
        
        # Output of the Root KDF is the Next root chain key (rk) and the chain key of the Sending KDF (cks)
        rk, cks = hkdf(dh_out, rk0, "ratchet")

        self.conns[name] = {"DHs": dhs, "DHr": dhr, "RK": rk, "CKs": cks, "CKr": None}

    def _init_receiver_session(self, name: str) -> None:
        if name not in self.certs:
            raise ValueError(f"Missing certificate for {name}")

        # The Receiver creates the new Root Chain key for its Root Chain
        rk = compute_dh(self._identity["private"], self.certs[name]["public_key"])

        # According to Signal 3.3, Bob uses cert key pair as the initial DHS.
        self.conns[name] = {"DHs": self._identity, "DHr": None, "RK": rk, "CKs": None, "CKr": None }

    def send_message(self, name: str, plaintext: str) -> tuple[dict, tuple[bytes, bytes]]:
        """
        Generate the message to be sent to another user.

        Inputs:
            name: str
            plaintext: str

        Returns:
            (header, ciphertext): tuple(dict, tuple(bytes, bytes))
        """
        
        ciphertext = ""

        # Start a session if there is none.
        if name not in self.conns.keys():
            self._init_sender_session(name)

        # Symmetric ratchet step
        next_ck, mk = self.kdf_ck(self.conns[name]["CKs"])
        self.conns[name]["CKs"] = next_ck

        # Government wrapper
        v_gov, c_gov, iv_gov = self.gov_wrap(mk)

        # New IV for the message
        receiver_iv = gen_random_salt()

        # Build the full header
        header = {
            "public_key": self.conns[name]["DHs"]["public"],
            "receiver_iv": receiver_iv,
            "v_gov": v_gov,
            "c_gov": c_gov,
            "iv_gov": iv_gov
        }

        # Encrypt: ciphertext = encrypt_with_gcm(mk, plaintext, receiver_iv, str(header))
        ciphertext = encrypt_with_gcm(mk, plaintext, receiver_iv, str(header))

        # Return the header and the ciphertext
        return header, ciphertext

    def receive_message(self, name: str, message: tuple[dict, tuple[bytes, bytes]]) -> str:
        """
        Decrypt a message received from another user.

        Inputs:
            name: str
            message: tuple(dict, tuple(bytes, bytes))

        Returns:
            plaintext: str
        """

        # Start a session if there is none.
        if name not in self.conns:
            self._init_receiver_session(name)

        header, ciphertext = message
        new_pk = header["public_key"]

        # Compare the old and new public key, if different, do 1 ratchet step
        connection = self.conns[name]
        old_pk = connection["DHr"] 
        if old_pk != new_pk:
            old_pair = connection["DHs"]
            new_pair = generate_eg()

            root_key, chain_key_recv = self.kdf_rk(connection["RK"], compute_dh(old_pair["private"], new_pk))
            root_key, chain_key_send = self.kdf_rk(root_key, compute_dh(new_pair["private"], new_pk))

            connection["CKs"] = chain_key_send
            connection["CKr"] = chain_key_recv
            connection["DHs"] = new_pair
            connection["RK"] = root_key
            connection["DHr"] = new_pk
        
        # Symmetric ratchet
        next_ck, mk = self.kdf_ck(connection["CKr"])
        connection["CKr"] = next_ck

        # Decrypt the message
        plaintext = decrypt_with_gcm(mk, ciphertext, header["receiver_iv"], str(header))

        self.conns[name] = connection
        return plaintext


    def kdf_ck(self, ck: bytes) -> tuple[bytes, bytes]:
        """
        Derive the next chain key and message key from the current chain key.

        Inputs:
            ck: Current chain key (32 bytes)
        
        Returns:
            (next_ck, mk): tuple of next chain key and message key (both 32 bytes)
        """
        if ck is None or len(ck) != 32:
            raise ValueError("Invalid chain key")
        mk = hmac_to_aes_key(ck, "1")
        next_ck = hmac_to_hmac_key(ck, "2")
        return next_ck, mk

    def kdf_rk(self, rk: bytes, dh_output: bytes) -> tuple[bytes, bytes]:
        new_rk, chain_key = hkdf(dh_output, rk, "ratchet")
        return new_rk, chain_key

    def gov_wrap(self, message_key: bytes) -> tuple[bytes, tuple[bytes, bytes], bytes]:
        # Generate a new key pair: r and g^r
        gov_pair = generate_eg()

        # compute the shared secret: shared_key = g^(d_gov * r) = pow(self.gov_public_key, r)
        gov_key = compute_dh(gov_pair["private"], self.gov_public_key)

        # turn the shared secret to AES key: converted_shared_key = hmac_to_aes_key(shared_key, gov_encryption_data_str)
        shared_key = hmac_to_aes_key(gov_key, gov_encryption_data_str)

        # encrypt the message key with the AES key: ciphertext = c_gov = encrypt_with_gcm(key = converted_shared_key, plaintext = mk, iv = gen_random_salt())
        v_gov = gov_pair["public"]
        iv_gov = gen_random_salt()
        c_gov = encrypt_with_gcm(key = shared_key, plaintext = message_key, iv = iv_gov)
 
        return v_gov, c_gov, iv_gov