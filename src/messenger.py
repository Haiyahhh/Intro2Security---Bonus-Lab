###############################################################################
# CS 255
# 1/12/25
# 
# messenger.py
# ______________
# Please implement the functions below according to the assignment spec
###############################################################################
from email import header, message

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

    @staticmethod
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

    @staticmethod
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
        pair = generate_eg()
        self._identity = pair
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
        if not isinstance(certificate, dict) or "username" not in certificate or "public_key" not in certificate:
            raise ValueError("Tampering detected!")
        if not verify_with_ecdsa(self.ca_public_key, str(certificate), signature):
            raise ValueError("Tampering detected!")
        self.certs[certificate["username"]] = certificate        

    def _init_sender_session(self, name: str) -> None:
        if name not in self.certs:
            raise ValueError(f"Missing certificate for {name}")
        dhr = self.certs[name]["public_key"]
        rk0 = compute_dh(self._identity["private"], dhr)
        dhs = generate_eg()
        dh_out = compute_dh(dhs["private"], dhr)
        rk, cks = hkdf(dh_out, rk0, "ratchet")
        self.conns[name] = {"DHs": dhs, "DHr": dhr, "rk": rk, "CKs": cks, "CKr": None}

    def _init_receiver_session(self, name: str) -> None:
        if name not in self.certs:
            raise ValueError(f"Missing certificate for {name}")
        rk = compute_dh(self._identity["private"], self.certs[name]["public_key"])
        # According to Signal 3.3, Bob uses cert key pair as the initial DHS.
        self.conns[name] = {"DHs": self._identity, "DHr": None, "rk": rk, "CKs": None, "CKr": None }

    def send_message(self, name: str, plaintext: str) -> tuple[dict, tuple[bytes, bytes]]:
        """
        Generate the message to be sent to another user.

        Inputs:
            name: str
            plaintext: str

        Returns:
            (header, ciphertext): tuple(dict, tuple(bytes, bytes))
        """
        raise NotImplementedError("not implemented!")
        header = {}
        ciphertext = ""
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
        raise NotImplementedError("not implemented!")
        header, ciphertext = message
        plaintext = ""
        return plaintext