# Limits check on v3: tampered message, out-of-order delivery, forged ratchet key.
# Run: python3 presentation/slides/evidence/limits_check.py ../ratchet-v3/src
import sys, os, copy
sys.path.insert(0, sys.argv[1])
from messenger import MessengerClient
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa
ca, gov = generate_ecdsa(), generate_eg()
def pair():
    a = MessengerClient(ca["public"], gov["public"]); b = MessengerClient(ca["public"], gov["public"])
    ca_, cb = a.generate_certificate("alice"), b.generate_certificate("bob")
    a.receive_certificate(cb, sign_with_ecdsa(ca["private"], str(cb))); b.receive_certificate(ca_, sign_with_ecdsa(ca["private"], str(ca_)))
    return a, b
# 1) one tampered message, then a real one
a, b = pair()
print("m1:", b.receive_message("alice", a.send_message("bob", "m1")))
h, (ct, tag) = a.send_message("bob", "m2")
try: b.receive_message("alice", (h, (ct, bytes(16)))); print("tampered accepted?!")
except Exception as e: print("tampered m2 rejected:", type(e).__name__, e)
try: print("m3:", b.receive_message("alice", a.send_message("bob", "m3")))
except Exception as e: print("real m3 after tampered m2:", type(e).__name__, e)
# 2) out of order
a, b = pair()
x1 = a.send_message("bob", "x1"); x2 = a.send_message("bob", "x2")
try: print("x2 first:", b.receive_message("alice", x2))
except Exception as e: print("x2 before x1:", type(e).__name__, e)
# 3) forged header key
a, b = pair()
print("y1:", b.receive_message("alice", a.send_message("bob", "y1")))
h, ct = a.send_message("bob", "y2"); h2 = dict(h); h2["public_key"] = generate_eg()["public"]
try: b.receive_message("alice", (h2, ct))
except Exception as e: print("forged key rejected:", e)
for m in ["y3", "y4"]:
    try: print(m+":", b.receive_message("alice", a.send_message("bob", m)))
    except Exception as e: print(m, "after forged key:", e)
