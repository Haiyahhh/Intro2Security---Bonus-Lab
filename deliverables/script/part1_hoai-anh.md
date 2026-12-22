# Part 1: Understand the problem

- Writer and speaker: **Nguyễn Hoài Anh**
- Time: **3:20** (8 slides: 1.1a–1.1g, 1.3). Max total: about 400 words.
- Goal of this part: the audience, who may never have heard of a ratchet, understands step by step what we protect, from whom, why one key is not enough, what the two ratchets do, and what we had to decide before coding. Explain in your own words, not the handout's.
- Sources: `docs/Lab-Double-Ratchet-Chat.md` (Background, Government access), Signal spec sections 1–3, `DECISIONS.md` (2026-12-19), your prompts `A01–A05`.
- Changed on 21/12 (H73, H76): the old 1.1 and 1.2 became the build-up 1.1a–1.1g, and 2.1 How we worked and 2.2 Version map moved to Uy. A suggested script for 1.1a–1.1g is in `notes/notes_for_hoai-anh.md`.

Rules: see `README.md`. Fill in only the `Script:` lines.

---

*(The opening slides 0.1–0.3 are Hoàng's. He ends with: "Hoài Anh will start with the problem." Then the part divider slide "Part 1: The Problem": no script, just click.)*

### 1.1a Chatting through a server we do not trust
- Speaker: Hoài Anh · Time: 0:25 · Max words: 55
- On the slide: diagram Alice's phone → Server → Bob's phone; ciphertext on both arrows; a key under each phone; Attacker above the server (reads every ciphertext; changes, replays, redirects messages). Two bullets: end-to-end encryption; the attacker can still tamper.
- Must say: what end-to-end encryption is, and that the attacker can still change, replay or redirect messages.
- Script:
  > Imagine Alice and Bob chatting through a server they do not trust. The server can read, change, replay, or redirect messages. End-to-end encryption means only their phones hold the keys, so the server sees ciphertext. But secrecy is not enough: each message must also reveal if it has been changed.

### 1.1b One key for every message?
- Speaker: Hoài Anh · Time: 0:25 · Max words: 55
- On the slide: six messages, all under one key K; a dashed red line "phone hacked: K stolen"; before / after. Three bullets.
- Must say: we assume every key on one phone is stolen at some moment; with one fixed key the whole conversation is open; so the key must change every message, without being sent.
- Script:
  > We assume a phone could be hacked, exposing every key on it at that moment. With one fixed key, a single theft could expose the whole conversation, past and future. So we need a new key for every message, derived on the phones and never sent.

### 1.1c What is a ratchet?
- Speaker: Hoài Anh · Time: 0:25 · Max words: 55
- On the slide: two bullets (a wheel that only turns forward; a key ratchet through a KDF); a chain: chain key 1 → KDF → chain key 2 → KDF → chain key 3, each KDF also gives a message key; a dashed arrow back, crossed out: "no way back".
- Must say: what a ratchet is, what a KDF is, and why it is one-way.
- Script:
  > A ratchet moves forward but not backward. Here, a one-way function called a KDF derives the next chain key from the current one. Each step also produces a message key. Knowing a later key should not let an attacker work backwards to earlier keys.

### 1.1d Symmetric ratchet: forward secrecy
- Speaker: Hoài Anh · Time: 0:25 · Max words: 55
- On the slide: four chain keys and their messages; the phone is hacked between 2 and 3: 1–2 green "safe: old keys are deleted", 3–4 red "exposed: the attacker can step forward". Two bullets.
- Must say: forward secrecy in one sentence, and why the symmetric ratchet alone is not enough.
- Script:
  > This gives forward secrecy: if a key is stolen now, old messages remain protected, as long as old keys were deleted. But the attacker can use the current chain key to calculate future keys. We need a way to recover after a break-in.

### 1.1e DH ratchet: break-in recovery
- Speaker: Hoài Anh · Time: 0:25 · Max words: 55
- On the slide: six messages: hacked after 2 (3–4 red), then "Bob replies with a new DH key pair" (5–6 green). Three bullets: what Diffie–Hellman is; a new key pair on every reply goes into the root key; break-in recovery.
- Must say: what Diffie–Hellman is, and how a new key pair on each reply locks the attacker out again.
- Script:
  > Diffie–Hellman lets two phones agree on a shared secret over an open network without sending it. When a phone replies with a new ratchet key pair, the new secret is mixed into the root key and starts fresh chains. An attacker without that new private key is locked out again: this is break-in recovery.

### 1.1f Both together: the Double Ratchet
- Speaker: Hoài Anh · Time: 0:20 · Max words: 45
- On the slide: the diagram from the old 1.2, with a green band "DH ratchet" (root chain) and a blue band "Symmetric ratchet" (sending and receiving chains), and one line for each.
- Must say: the two ratchets together; point to the two bands by their names (not "top" and "bottom").
- Script:
  > The Double Ratchet combines these mechanisms. The symmetric ratchet advances for every message, replacing the old chain key for forward secrecy. The DH ratchet advances when a new key arrives, creating a new root key and chains for break-in recovery. Together, they keep keys moving forward in two ways.

### 1.1g What our client must do
- Speaker: Hoài Anh · Time: 0:15 · Max words: 35
- On the slide: table Goal / Twist / Hard part.
- Must say: the goal (both properties), the twist (the government reads every message without our private keys), the hard part (both phones compute the same key at the same step).
- Script:
  > Our client must keep messages secret and detect changes, while providing forward secrecy and break-in recovery. There is a twist in this lab: the government must also be able to read every message without either user’s private keys. Since message keys change but are never sent, both phones must derive the same key at the same step.

### 1.3 What we had to decide before coding
- Speaker: Hoài Anh · Time: 0:40 · Max words: 80
- On the slide: table Question / Our answer (from `DECISIONS.md`), five rows.
- Must say: the five questions, briefly; each answer is one line in `DECISIONS.md`. Mention that the fourth one was wrong at first, and that Hoàng will show it (in `receive_message`, Part 2).
- Facts and evidence (the five rows):
  1. State per contact: `DHs, DHr, RK, CKs, CKr` (Signal spec section 3.2).
  2. Session start: `RK0 = DH(own cert key, peer cert key)`; the first sender makes a new key pair and does one root step.
  3. `hkdf(dh_out, RK, "ratchet")`; KDF_CK constants `"1"` for the message key and `"2"` for the next chain key.
  4. The receiver does a DH ratchet when the key in the header differs from `DHr` (we got this wrong first: `receive_message`, Part 2).
  5. The government copy: a fresh pair (r, g^r) per message; `mk` is encrypted under DH(r, government key).
- Script:
  > Before coding, we recorded our choices. For each contact, we keep our and their ratchet keys, a root key, and sending and receiving chain keys. We derive the starting root key from the certificate keys; the first sender then makes a new key pair and performs a root step. Our root KDF uses HKDF, and the chain KDF uses separate labels for the message key and next chain key. The receiver ratchets when the header key differs from the last key received. For government access, each message gets a fresh pair, and its message key is encrypted for the government. We wrote these decisions down before implementation. Uy will now walk through these steps, starting with the journey to the solution.
- **Last line (keep word for word):** "Uy will now walk through our journey to the solution."

---

*(Then Uy presents the part divider "Part 2: The Journey" and 2.1–2.6.)*
