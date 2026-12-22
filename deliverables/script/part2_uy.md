# Part 2 (main part): The journey to the solution

- Writer and speaker: **Trần Nhật Uy**
- Time: **3:50** (6 slides: 2.1–2.6). Max total: about 460 words.
- Goal of this part: open Part 2 (how we worked and the version map), then walk through the journey from our first version to `v3`, in time order. Show the real first version and the dead end (the template requires both). Where a real output exists, the slide shows the failure and the result side by side. Hoàng continues with sending and receiving (his code), where the AI failures and experiments come in.
- Sources: `WORKFLOW.md`, `DECISIONS.md` (the decisions, and the "Chênh lệch giữa kế hoạch và repo" table), the prompt files named on each slide, `deliverables/slides/evidence/`, and `git log`.
- The KDF chains are Hoài Anh's code and the government copy is Hoàng's. Read the cited prompt files before you write, and ask them if anything is unclear: you will present it, and anyone can be asked about it.

Rules: see `README.md`. Fill in only the `Script:` lines.

---

*(Hoài Anh ends Part 1 with: "Uy will now walk through our journey to the solution." Then the part divider slide "2 The journey to the solution": no script, just click.)*

### 2.1 How we worked
- Speaker: Uy · Time: 0:30 · Max words: 60
- On the slide: five bullets. A plan with versions (P01) · one branch per task, merged by pull request with merge commits · every prompt is a file · every decision is a line in `DECISIONS.md` · experiments run on old tags with `git worktree`.
- Must say: why each habit matters for the evidence. The git log is the real history; experiments can be rerun on old versions.
- Facts and evidence: `WORKFLOW.md`, `DECISIONS.md` (2026-12-19 lines), P01, P11, P13.
- Script:
  > Before writing code, we set five habits so all our evidence is real. [point to the bullets] We planned our versions first, worked on one branch per task, and merged with merge commits so the git log keeps our true history. Every prompt became a file, every decision went into our decision log, and we can rerun experiments on any old version.

### 2.2 Version map
- Speaker: Uy · Time: 0:40 · Max words: 80
- On the slide: v0 → v1 → v2 → v2.1 → v2.2 → v3, with dates and five labelled arrows (certificates, key chains, `gov_wrap`, send + government copy, receive fix), plus a dashed side box for the dead end (`gov_wrap` written by AI alone).
- Must say: each arrow is what changed between two versions; no step numbers (removed on 21/12, H78). `v2.2` was tagged after the fact (commit `fc6bee5`), because our experiments ran on it and it shows the state after sending and before the receive fix. Two changes from the plan: the dead end (before `v2.1`), and the planned one-way-chain `v2` was skipped.
- Facts and evidence: tags v0 17/12, v1 19/12, v2 20/12, v2.1 21/12 00:17, v2.2 20/12, v3 20/12. `DECISIONS.md` table rows 1–3 and 5.
- Script:
  > Here is our version map, from `v0` to `v3`. [point to the arrows] Each numbered arrow is one step slide. We tagged `v2.2` after the fact because our experiments ran on it, showing the state between steps 4 and 5. Two things changed from our original plan: we hit a dead end at step 3 [point to the dashed box], and we skipped the planned one-way-chain `v2`. Let's walk through these steps, starting with our first version.

### 2.3 Our first version (v1)
- Speaker: Uy · Time: 0:40 · Max words: 80
- On the slide: shortened code of `generate_certificate` and `receive_certificate` from tag `v1`; result: tests 1, 6, 11 ✓, the other 15 crash.
- Must say: this is our real first code. You asked Gemini what the functions need, then wrote them. Explain in plain words what each function does: the key pair, `self._identity`, checking the CA signature on `str(certificate)`. Session setup is in the same version.
- Facts and evidence: U02, U03, U06; commits `3aa004a` and `9cde4c4`; `E01_tests_v1.txt`: 3 passed, errors=15.
- Script:
  > This is our real first working code, tag v1. [point to the code] I asked Gemini what the certificate methods needed, then wrote them myself. `generate_certificate` creates our ElGamal key pair, stores it in `self._identity`, and returns only the username and public key. `receive_certificate` checks the CA signature on `str(certificate)`. Session setup is in v1 too. Three tests pass; the other fifteen still crash.

### 2.4 Certificates and the session start (v0 → v1)
- Speaker: Uy · Time: 0:40 · Max words: 80
- On the slide: Problem / Prompt / AI said / We did / Result.
  - Problem: test 6 checks the exact error text; both phones must reach the same `RK0`.
  - Prompt: U07 "Kiểm tra xem hàm receive của tôi đã chính xác hay chưa?" (with the English translation).
  - AI said: typo `isistance`; the message needs "!" (U08).
  - We did: fixed both. U16 found that the session code used other names than the certificate code; renamed them to match.
  - Result: tests 1, 6, 11 ✓.
  - Images: failure `E01_tests_v0.txt` (0 of 18) | result `E01_tests_v1.txt` (3 of 18), as terminal images.
- Must say: the story of this step, in your words.
- Facts and evidence: U07, U08, U16; `E01_tests_v1.txt`.
- Script:
  > Getting to v1 was not smooth at first. Test 6 checks the exact error text, and both phones must derive the same root key. When I asked Gemini to review my code, it caught a typo, `isistance`, and a missing exclamation mark in `"Tampering detected!"`. Then a second review caught mismatched key names between certificates and session setup. [click] [point to the terminal images] Once we aligned them, passing tests moved from zero at v0 to three at v1.

### 2.5 The two KDF chains (v1 → v2)
- Speaker: Uy · Time: 0:40 · Max words: 80
- On the slide: Problem / Prompt / AI said / We did / Result.
  - Problem: build KDF_RK and KDF_CK from `lib.py` functions only.
  - Prompt: A05 "Hàm DH, KDF_RK, KDF_CK được tính như thế nào?" (with the English translation).
  - AI said: KDF_RK is HKDF with the root key as salt; KDF_CK is an HMAC with a different constant for each output.
  - We did: `mk = hmac_to_aes_key(ck, "1")`, `next = hmac_to_hmac_key(ck, "2")`, `hkdf(dh_out, RK, "ratchet")`, the same order as the session code.
  - Result: still tests 1, 6, 11, because nothing calls the KDFs yet. A second copy without `self` stayed in the file (open item).
  - Image: `E01_tests_v2.txt` (still 3 of 18): an honest "no change".
- Must say: this was Hoài Anh's step. Be honest that the test count did not move.
- Facts and evidence: A05; `DECISIONS.md` 2026-12-20 (Hoài Anh); PR #4, tag v2; `E01_tests_v2.txt`; `DECISIONS.md` table row 7 (the two copies).
- Script:
  > Arrow two on the map was Hoài Anh's step: building both KDF chains using only `lib.py`. Hoài Anh asked ChatGPT how `KDF_RK` and `KDF_CK` work. We used `"1"` for the message key, `"2"` for the next chain key, and matched our `hkdf` argument order. [point to the terminal image] Honestly, v2 still passed only three tests, because nothing called these KDFs yet, and they had no `self`.

### 2.6 A dead end, then `gov_wrap` (v2 → v2.1)
- Speaker: Uy · Time: 0:40 · Max words: 80
- On the slide: Idea / Problem / Prompt / We did / Learned.
  - Idea: let the AI write `gov_wrap` in one go, before the plan was made.
  - Problem: nobody could explain it line by line, and it had no prompt log.
  - Prompt: P08 "nah, now I think I'll do the gov wrap all over again …"
  - We did: deleted it and rewrote it from the handout by asking questions (H12–H14): a fresh (r, g^r) for each message.
  - Learned: code we cannot explain is worth nothing in a 50% oral defense.
- Must say: why throwing it away was the right call.
- Facts and evidence: P08; `DECISIONS.md` 2026-12-19 (Hoàng, rewrite `gov_wrap`); PR #5, tag v2.1.
- Script:
  > Arrow three began with a dead end. [point to Before the repo] Before our repo existed, AI had written a short `gov_wrap` for us. While planning, we decided not to use it and to write it again from scratch. [point to We did] Hoàng rebuilt it from the handout by asking questions, with a fresh key pair for each message. The code was short, but our goal was the journey, not the result. Hoàng will now take over from step 4, where his sending and receiving code comes in.
- **Last line (keep word for word):** "Hoàng will now take over with sending and receiving, where his code comes in."
