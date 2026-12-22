# Government check on v3 (re-run of the H28 test): a "criminal" Alice whose gov_wrap
# puts random bytes in c_gov. Nothing else changes. gov_decrypt is the one from tests/.
# Run: python3 gov_check.py ~/Documents/ratchet-v3
import sys, os
sys.path.insert(0, os.path.join(sys.argv[1], "src")); sys.path.insert(0, os.path.join(sys.argv[1], "tests"))
from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa
from test_messenger import gov_decrypt
class CriminalClient(MessengerClient):
    def gov_wrap(self, mk):
        v_gov, (c, tag), iv_gov = super().gov_wrap(mk)
        return v_gov, (os.urandom(len(c)), tag), iv_gov
ca, gov = generate_ecdsa(), generate_eg()
a = CriminalClient(ca["public"], gov["public"]); b = MessengerClient(ca["public"], gov["public"])
ca_, cb = a.generate_certificate("alice"), b.generate_certificate("bob")
a.receive_certificate(cb, sign_with_ecdsa(ca["private"], str(cb))); b.receive_certificate(ca_, sign_with_ecdsa(ca["private"], str(ca_)))
m = a.send_message("bob", "meet at the docks")
print("Bob reads:", b.receive_message("alice", m))
try: print("Government reads:", gov_decrypt(gov["private"], m))
except Exception as e: print("Government fails:", type(e).__name__, e)
