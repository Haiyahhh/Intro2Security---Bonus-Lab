# Part 2 (main part): The journey to the solution

- Writer and speaker: **Trần Nhật Uy**
- Time: **3:50** (6 slides: 2.3–2.8). Max total: about 450 words.
- Goal of this part: walk through the journey from our first version to `v3`, step by step, in time order. Show the real first version and the dead end (the template requires both). Hoàng presents the AI mistakes and the experiment table after you. Hoài Anh has already shown the version map, so refer back to its numbered arrows.
- Sources: `DECISIONS.md` (the decisions, and the "Chênh lệch giữa kế hoạch và repo" table), the prompt files named on each slide, `presentation/slides/evidence/`, and `git log`.
- Steps 2–5 are Hoài Anh's and Hoàng's code. Read the cited prompt files before you write, and ask them if anything is unclear: you will present it, and anyone can be asked about it.

Rules: see `README.md`. Fill in only the `Script:` lines.

---

*(Hoài Anh presents the Part 2 divider, 2.1 How we worked and 2.2 Version map, and ends with: "Uy will now walk through these steps, starting with our first version.")*

### 2.3 Our first version (v1)
- Speaker: Uy · Time: 0:35 · Max words: 70
- On the slide: shortened code of `generate_certificate` and `receive_certificate` from tag `v1`; result: tests 1, 6, 11 ✓, the other 15 crash.
- Must say: this is our real first code. You asked Gemini what the functions need, then wrote them. Explain in plain words what each function does: the key pair, `self._identity`, checking the CA signature on `str(certificate)`. Session setup is in the same version.
- Facts and evidence: U02, U03, U06; commits `3aa004a` and `9cde4c4`; `E01_tests_v1.txt`: 3 passed, errors=15.
- Script:
  > (write here)

### 2.4 Step 1: certificates and the session start (v0 → v1)
- Speaker: Uy · Time: 0:35 · Max words: 70
- On the slide: Problem / Prompt / AI said / We did / Result.
  - Problem: test 6 checks the exact error text; both phones must reach the same `RK0`.
  - Prompt: U07 "Kiểm tra xem hàm receive của tôi đã chính xác hay chưa?" (with the English translation).
  - AI said: typo `isistance`; the message needs "!" (U08).
  - We did: fixed both. U16 found that the session code used other names than the certificate code; renamed them to match.
  - Result: tests 1, 6, 11 ✓.
- Must say: the story of this step, in your words.
- Facts and evidence: U07, U08, U16; `E01_tests_v1.txt`.
- Script:
  > (write here)

### 2.5 Step 2: the two KDF chains (v1 → v2)
- Speaker: Uy · Time: 0:35 · Max words: 70
- On the slide: Problem / Prompt / AI said / We did / Result.
  - Problem: build KDF_RK and KDF_CK from `lib.py` functions only.
  - Prompt: A05 "Hàm DH, KDF_RK, KDF_CK được tính như thế nào?" (with the English translation).
  - AI said: KDF_RK is HKDF with the root key as salt; KDF_CK is an HMAC with a different constant for each output.
  - We did: `mk = hmac_to_aes_key(ck, "1")`, `next = hmac_to_hmac_key(ck, "2")`, `hkdf(dh_out, RK, "ratchet")`, the same order as the session code.
  - Result: still tests 1, 6, 11, because nothing calls the KDFs yet. A second copy without `self` stayed in the file (open item).
- Must say: this was Hoài Anh's step. Be honest that the test count did not move.
- Facts and evidence: A05; `DECISIONS.md` 2026-12-20 (Hoài Anh); PR #4, tag v2; `E01_tests_v2.txt`; `DECISIONS.md` table row 7 (the two copies).
- Script:
  > (write here)

### 2.6 Step 3: a dead end, then `gov_wrap` (v2 → v2.1)
- Speaker: Uy · Time: 0:35 · Max words: 70
- On the slide: Idea / Problem / Prompt / We did / Learned.
  - Idea: let the AI write `gov_wrap` in one go, before the plan was made.
  - Problem: nobody could explain it line by line, and it had no prompt log.
  - Prompt: P08 "nah, now I think I'll do the gov wrap all over again …"
  - We did: deleted it and rewrote it from the handout by asking questions (H12–H14): a fresh (r, g^r) for each message.
  - Learned: code we cannot explain is worth nothing in a 50% oral defense.
- Must say: why throwing it away was the right call.
- Facts and evidence: P08; `DECISIONS.md` 2026-12-19 (Hoàng, rewrite `gov_wrap`); PR #5, tag v2.1.
- Script:
  > (write here)

### 2.7 Step 4: the government got a 64-byte key (v2.1 → v2.2)
- Speaker: Uy · Time: 0:45 · Max words: 90
- On the slide: Problem / Prompt / AI said / We did / Result.
  - Problem: E04 gives `ValueError: Incorrect AES key length (64 bytes)`.
  - Prompt: H23, the traceback plus "what is this error".
  - AI said: `mk.hex()` turns 32 bytes into 64 hex characters, so encrypt the raw key.
  - We did: did not trust it, because `lib.py` says `plaintext: str` (H24). Read the function body: it only encodes when the input is a `str`. Checked: 32 bytes in, 32 bytes out.
  - Result: E04 prints `hello bob` ✓, test 5 ✓, 12 of 18 tests pass at `v2.2`.
- Must say: the important part is that we checked the AI's answer instead of copying it.
- Facts and evidence: H23, H24; the `.hex()` was only in the uncommitted working copy, never in PR #5 (`DECISIONS.md` correction line); `E01_tests_fc6bee5.txt` (= v2.2); `E04_output_v3.txt`.
- Script:
  > (write here)

### 2.8 Step 5: the receiver ratcheted on every message (v2.2 → v3)
- Speaker: Uy · Time: 0:45 · Max words: 90
- On the slide: Problem / Prompt / AI said / Result, plus Before/After code.
  - Problem: in E05, Bob's 2nd message in a row fails with `MAC check failed`; tests 4, 9, 10, 15 fail.
  - Prompt: H25 "why is experiment 5 failed?"
  - AI said: the check compares the sender's key with our own key. They are never equal, so we ratchet on every message. Compare with `DHr` instead (spec section 3.5).
  - Result: a two-line fix; E05 prints `True True True`; the 16 required tests ✓, and bonus tests 17, 18 ✓ too (explained on slide 2.10).
- Must say: explain why comparing with our own key is wrong, using `[point to Before / After]`.
- Facts and evidence: H25; `E05_output_fc6bee5.txt` (= v2.2), `E05_output_v3.txt`, `E01_tests_v3.txt`; commit `22f99d1`.
- Script:
  > (write here)
- **Last line (keep word for word):** "Hoàng will now show where the AI was wrong, and what our experiments showed."
