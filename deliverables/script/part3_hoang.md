# Opening + end of Part 2 + Part 3: The final solution + closing

- Writer and speaker: **Đặng Minh Hoàng**
- Time: **0:45** opening (0.1–0.3) + **3:50** end of Part 2 (2.7–2.11) + **3:05** Part 3 (3.1a–b, 3.2a–b, 3.4, 3.5) = **7:40**. Max total: about 1000 words.
- Goal: open the talk as group lead (who we are, who did what, the plan of the talk); then show that we understand every part of the final design (`v3`) and its limits.
- Sources: `src/messenger.py` at tag `v3`, `DECISIONS.md`, H12, H25, H28, `deliverables/slides/evidence/limits_check_output_v3.txt`.

Rules: see `README.md`.

---

## Opening

### 0.1 Title
- Speaker: Hoàng · Time: 0:15 · Max words: 30
- On the slide: "Double Ratchet Chat"; subtitle "How we built a Signal-style end-to-end encrypted messenger"; the three names; course name (on the SoICT title banner).
- Must say: greeting; who we are; what we built, in one sentence.
- Facts and evidence: names: Trần Nhật Uy, Nguyễn Hoài Anh, Đặng Minh Hoàng.
- Script:
  > Good afternoon, we are Uy, Hoài Anh and Hoàng from group 5, and we're here to present about the Bonus Lab about End-to-end encryption with Double Ratchet.

### 0.2 Who did what
- Speaker: Hoàng · Time: 0:20 · Max words: 45
- On the slide: table Member / Wrote / AI tool / Presents; one line: "70 prompt files, all in the appendix" (count again before the talk).
- Must say: who wrote which functions; everyone used AI and every prompt is logged; the appendix has the evidence.
- Facts and evidence: Hoài Anh: `kdf_ck`, `kdf_rk` (ChatGPT). Uy: certificates and session setup (Gemini). Hoàng: `gov_wrap`, `send_message`, `receive_message`, experiments (Claude). Prompt files on 20/12: P01–P16, U01–U18, A01–A05, H01–H31 (70).
- Script:
  > This is our contribution table. We split the work by function. Uy built the certificates and the session initialization, Hoài Anh took care of the key chains, and I did sending, receiving and the government copy. And we as per the lab specification, we come clean with using AI in help in us in the planning, coding, testing, and presenting. Yes we used AI to create this slide as well as give the first skeleton for the script.

### 0.3 This talk in three parts
- Speaker: Hoàng · Time: 0:10 · Max words: 25
- On the slide: 1. The problem (Hoài Anh) · 2. The journey (Uy, Hoàng) · 3. The final solution (Hoàng).
- Must say: the three parts and who presents each.
- **Last line (keep word for word):** "Hoài Anh will start with the problem."
- Script:
  > Hoài Anh sets up the problem, Uy and I tell the journey of our lab development, and I end with our design.  So, Hoai Anh, it's time for your part.

---

## End of Part 2

*(Uy ends with: "Hoàng will now take over with sending and receiving, where his code comes in.")*

*(send_message: six slides, 1:20 in total.)*

### 2.7a How I started sending and receiving (v2.1 → v2.2)
- Speaker: Hoàng · Time: 0:20 · Max words: 50
- On the slide: text only, three short lines. Read the Signal spec again · asked Claude to list what a client does to send (H17) and to receive (H18) · wrote each step as a comment, then the code under it.
- Must say: from here the code is Hoàng's; the steps came first, as comments, then the code.
- Facts and evidence: H17, H18 (what was done: "soạn ra comment từng bước cho `send_message()` / `receive_message()`").
- Script:
  > From here on, the code is mine: sending and receiving. Before writing a line, I read the Signal spec again and asked Claude to list what a client does to send and to receive. I wrote those steps as comments first, then filled in the code.

### 2.7b The AI's experiment crashed, and why
- Speaker: Hoàng · Time: 0:25 · Max words: 50
- On the slide: Prompt H20 "I need to test only it without rely on the test_messenger.py file" → 9 checks, too long. Prompt H21 "those test you give is still too complicated" → a short script, which crashed when Claude ran it:
  `rk0 = compute_dh(self._identity["private"], dhr)` / `TypeError: 'NoneType' object is not subscriptable`.
  Why: the script never called `alice.generate_certificate("alice")`, so `self._identity` was still `None` and Alice had no private key for `rk0`. Fix: that one line (`experiments/E02_send_message/E02_send_message.py`, line 17).
- Must say: what the crash was, why it happened (no certificate → no identity key → no root key), and the one-line fix.
- Facts and evidence: H20, H21; the crash output is from the Claude Code session of H21 (Claude ran the short script on a copy before handing it over; the line was added before Hoàng ran it); `E02_send_message.py` line 17; `messenger.py` `_init_sender_session` (`rk0 = compute_dh(self._identity["private"], ...)`).
- Script:
  > To test sending alone, I asked for an experiment, and got nine checks: far more than I could follow. I asked for something short. When Claude ran it, it crashed: it never created Alice's certificate, so Alice had no private key to start the session. One line fixed it.

### 2.7c The short experiment finds our bug
- Speaker: Hoàng · Time: 0:15 · Max words: 40
- On the slide: one large image, `experiments/E02_send_message/test1_res.png` (`KeyError: 'bob'`), with the faulty line under it: `if name in self.conns.keys():`, and a one-line caption: "the session is created only if it already exists".
- Must say: what the bug was and why it crashed: on the first send `self.conns` is empty, the condition is `False`, no session is created, and the next line reads `self.conns["bob"]`.
- Facts and evidence: H22; `E02_send_message/test1_res.png`.
- Script:
  > [point to the error] Then the short script found my own bug: KeyError, bob. I had written "if name in conns", so a session was only created when one already existed. On the first message there was none, so it crashed.

### 2.7d Fix 1: the missing "not"
- Speaker: Hoàng · Time: 0:06 · Max words: 15
- On the slide: Before/After: `if name in self.conns.keys():` → `if name not in self.conns.keys():`; under it, the fixed lines cropped from Hoàng's Sublime Text screenshot of `send_message`, with `not` boxed.
- Must say: the fix.
- Facts and evidence: H22 (the `not`); `src/messenger.py` `send_message`.
- Script:
  > [point to the fix] Adding one word, "not", fixed that.

### 2.7e Bug 2: AttributeError
- Speaker: Hoàng · Time: 0:08 · Max words: 25
- On the slide: the image `experiments/E02_send_message/test2_res.png` (`AttributeError: 'dict' object has no attribute 'CKs'`), boxed; two lines: the state is a dictionary; we read it with a dot.
- Must say: the second error and why.
- Facts and evidence: H22 (the warning that `AttributeError` comes next); `E02_send_message/test2_res.png`.
- Script:
  > Then a second error: I read the chain key with a dot, like an object, but each contact's state is a dictionary.

### 2.7f Fix 2: square brackets
- Speaker: Hoàng · Time: 0:06 · Max words: 20
- On the slide: Before/After: `self.conns[name].CKs` → `self.conns[name]["CKs"]`; the fixed lines cropped from the Sublime Text screenshot; under them the image `experiments/E02_send_message/test3_res.png` (the five header fields).
- Must say: the fix; sending now works.
- Facts and evidence: H22; `E02_send_message/test3_res.png`.
- Script:
  > So it needs square brackets. [point to the output] After that, Alice's header has all five fields: sending works.

*(Government copy: three slides, 0:45 in total.)*

### 2.8a The government cannot read the message (v2.1 → v2.2)
- Speaker: Hoàng · Time: 0:10 · Max words: 20
- On the slide: one large image, `experiments/E04_government_wrap/test1_res.png`, cropped to the last lines, with `ValueError: Incorrect AES key length (64 bytes)` highlighted.
- Must say: the problem in one sentence.
- Facts and evidence: `E04_government_wrap/test1_res.png`.
- Script:
  > [point to the error] Next, the government could not read anything. Its key was sixty-four bytes, and AES takes at most thirty-two.

### 2.8b What the AI said, and why we did not just accept it
- Speaker: Hoàng · Time: 0:23 · Max words: 50
- On the slide: two quotes side by side. Left, H23: "`.hex()` turns 32 bytes into 64 hex characters: encrypt the raw key." Right, H24 (our question): "the source code of `encrypt_with_gcm()` explicitly said that the plaintext is a str?" with the answer under it: "it only encodes when the input is a `str`; bytes pass through".
- Must say: we checked the AI's answer instead of copying it.
- Facts and evidence: H23, H24; `src/lib.py` `encrypt_with_gcm`. The `.hex()` was only in the uncommitted working copy, never in PR #5 (`DECISIONS.md` correction line).
- Script:
  > I asked AI about this and it blamed my hex call, which turns the key into text twice as long. I was not convinced because the library says the plaintext is a string. So I asked, are you sure? It showed me the function body: bytes pass straight through.

### 2.8c Fixed: the government reads `hello bob`
- Speaker: Hoàng · Time: 0:12 · Max words: 25
- On the slide: Before/After one line: `plaintext = message_key.hex()` → `plaintext = message_key`, above the image `experiments/E04_government_wrap/test2_res.png` (`hello bob`). Footer: 12 of 18 tests at `v2.2`.
- Must say: the fix and the test count.
- Facts and evidence: `E04_government_wrap/test2_res.png`; `E01_tests_fc6bee5.txt` (= v2.2).
- Script:
  > [point to the fix] So I sent the raw key to fix this just like the AI said. [point to the output] The government experiment printed hello bob, and we were at twelve of eighteen tests.

*(receive_message: three slides, 0:45 in total.)*

### 2.9a A conversation breaks at message 3 (v2.2 → v3)
- Speaker: Hoàng · Time: 0:15 · Max words: 30
- On the slide: one large image, `experiments/E05_conversation/test2_res.png` (`True`, `True`, then `MAC check failed`), with a caption: "tests 4, 9, 10, 15 fail the same way".
- Must say: the problem: one exchange works, a conversation does not.
- Facts and evidence: `E05_conversation/test2_res.png`; `E05_output_fc6bee5.txt`; `E01_tests_fc6bee5.txt`.
- Script:
  > Then a real back-and-forth, our conversation experiment. [point to the error] Two messages went through, then Bob's second message in a row failed: MAC check failed. Four more tests broke the same way.

### 2.9b Why: we compared with our own key
- Speaker: Hoàng · Time: 0:20 · Max words: 50
- On the slide: the prompt H25 "why is experiment 5 failed?" and the AI's answer in one line: "you compare the sender's key with your own key (`DHs`): never equal, so you ratchet on every message; compare with `DHr`". Below, left: the wrong line at `v2.2` (Sublime screenshot, `old_pk = connection["DHs"]["public"]` boxed); right: "This failure was ours. The AI's receive plan already said compare with `DHr`; we wrote `DHs`."
- Must say: why comparing with our own key is wrong; the failure was ours, not the AI's.
- Facts and evidence: H25; H18 step 3; spec section 3.5.
- Script:
  > I asked the AI, and it spotted it: [point to the boxed line] my receiver compared the incoming key with its own key. Two people's keys are never equal, so it ratcheted on every message. The embarrassing part: its earlier plan already said to compare with the last key received. I wrote the wrong one.

### 2.9c Fixed: the conversation works
- Speaker: Hoàng · Time: 0:10 · Max words: 20
- On the slide: Before/After code (`old_pk = connection["DHs"]["public"]` → `if new_pk != connection["DHr"]: connection["DHr"] = new_pk`) above the image `experiments/E05_conversation/test3_res.png` (`True True True`). Footer: 16 of 16 required tests, and 17, 18 too (see 3.4).
- Must say: the two-line fix and the result.
- Facts and evidence: commit `22f99d1`; `E05_output_v3.txt`; `E01_tests_v3.txt`.
- Script:
  > [point to Before / After] Two lines: compare with the last key received, then store it. [point to the output] True, true, true, and all eighteen tests passed.

### 2.10 Recap: which version fixed what
- Speaker: Hoàng · Time: 0:25 · Max words: 55
- On the slide: ✓/✗ table. Rows are test groups; columns v0, v1, v2, v2.1, v2.2, v3; bottom row "tests passed": 0, 3, 3, 3, 12, 18. A footnote under the "Tests 17, 18" row: "bonus not done; these tests never deliver a message early (see 3.4)".
- Must say: one line connecting the jumps to the steps; the 17/18 teaser.
- Facts and evidence: `deliverables/slides/evidence/E01_tests_*.txt`; `DECISIONS.md` table row 11.
- Script:
  > So here is the whole journey on one page. [point down the columns] Certificates work from v1, the government copy from v2.2, and full conversations only at v3. [point to the row for tests 17 and 18] And one surprise: tests 17 and 18 pass, though we never did the bonus. I will come back to that.

### 2.11 How our prompts changed
- Speaker: Hoàng · Time: 0:35 · Max words: 70
- On the slide: three columns, each with a quoted prompt. Day 1 "what do I do?" (U01) · Day 2 "here is our failure" (H22) · Day 2 "are you sure?" (H24).
- Must say: we moved from asking for a plan, to debugging with our own output, to challenging the answer.
- Script:
  > Looking back, the way we talked to the AI changed. On day one, Uy simply asked it what to do first. By day two, I was pasting in our own tracebacks and asking about one line. And soon I was arguing back, like with that hex call. We stopped asking for plans and started bringing evidence. That brings us to the final design.

---

## Part 3

*(Part divider slide "3 The final solution": no script, just click.)*

### 3.1a Sending one message: steps
- Speaker: Hoàng · Time: 0:35 · Max words: 70
- On the slide: five numbered steps (start a session if needed · KDF_CK → mk · government copy → c_gov · build the header · AES-GCM encrypt with AD = str(header)), and a small table of the five header fields.
- Must say: the order of the steps; the chain moves on, so old keys are gone; what the government copy is.
- Facts and evidence: `send_message` and `gov_wrap` in `src/messenger.py`; test 5; H12, H17.
- Script:
  > Let me walk you through sending one message. First, my sending chain moves one step. That gives a fresh message key, `mk`, and the old chain key is thrown away, so nobody can go back. Then the government's copy. For this message alone I make a brand-new key pair, combine it with the government's public key, and use the result to lock up `mk`. That locked box is `c_gov`.

### 3.1b Sending one message: data flow
- Speaker: Hoàng · Time: 0:25 · Max words: 50
- On the slide: figure. CKs → KDF_CK → mk + next CKs; mk → gov_wrap (new pair (r, g^r), k = HMAC(DH(r, gov key)), c_gov = AES-GCM_k(mk)) → header {public_key = DHs, receiver_iv, v_gov, c_gov, iv_gov}; mk + plaintext + header (as AD) → AES-GCM → send (header, ciphertext). One line: "The header is complete before encryption, so every header field is authenticated."
- Must say: why the header must be finished before encrypting.
- Facts and evidence: `send_message` in `src/messenger.py`; test 5.
- Script:
  > [point to header] It all goes into the header, with my ratchet key and a fresh IV. [point to AES-GCM] Only then do I encrypt the text, with the whole header as associated data. So if anyone touches the header, even `c_gov`, decryption fails.

### 3.2a Receiving one message: steps
- Speaker: Hoàng · Time: 0:25 · Max words: 50
- On the slide: four numbered steps (start a session if needed · DH ratchet if the header key ≠ DHr · KDF_CK → mk · AES-GCM decrypt with AD = str(header)), and a small table of the five state values.
- Must say: the steps; that storage does not grow.
- Facts and evidence: `receive_message` in `src/messenger.py`; H18, H25.
- Script:
  > Receiving is the mirror image. If this is Bob's first message, I set up the session from our two certificates. Then I look at the key in the header. Same as last time, `DHr`? Then I just step my receiving chain. [point to the table] And however long we chat, each contact costs just these five values.

### 3.2b Receiving one message: data flow
- Speaker: Hoàng · Time: 0:20 · Max words: 40
- On the slide: figure. header public_key → "= DHr?"; same → CKr; new → DH ratchet box (KDF_RK → RK, new CKr · new key pair DHs · KDF_RK → RK, new CKs · store DHr); CKr → KDF_CK → mk + next CKr; mk + ciphertext → AES-GCM decrypt (AD = str(header)) → plaintext. One line: "A DH ratchet only when the key is new: one per reply, not one per message."
- Must say: when the DH ratchet happens and what it changes.
- Facts and evidence: `receive_message` in `src/messenger.py` (v3); `DECISIONS.md` 2026-12-20 (ratchet only when the key differs from `DHr`).
- Script:
  > [point to the ratchet] A new key means Bob has replied, so I ratchet: one root step for a new receiving chain, a fresh key pair of my own, and a second root step for my next sending chain.

### 3.4a Limit: one forged message breaks the session
- Speaker: Hoàng · Time: 0:19 · Max words: 40
- On the slide: left, `receive_message` at `v3` in Sublime (line 197 `connection = self.conns[name]`, the state writes 206–210 and 213–214, the decrypt on 217, all boxed); right, the limits check output (forged key rejected, y3 and y4 fail). Below: Why (not a copy: the keys change before the MAC check) and Result.
- Must say: the state changes before the check, so one fake ratchet key breaks every later message.
- Facts and evidence: `limits_check_output_v3.txt`; `receive_message` in `src/messenger.py` at `v3`.
- Script:
  > It is not perfect, and we tested where it breaks. The worst: one forged message can kill a session. [point to line 197] We change the stored keys before checking the message, so a fake ratchet key ruins it and everything after.

### 3.4b Limit: no out-of-order delivery
- Speaker: Hoàng · Time: 0:12 · Max words: 25
- On the slide: left, test 17 in `tests/test_messenger.py` in Sublime (the name, the docstring "Bob can handle shuffled messages", lines 423–433 with the in-order receives boxed); right, "Send message 2 first:" and the `x2 before x1: ValueError MAC check failed` line from the limits check.
- Must say: no bonus; tests 17 and 18 pass only because nothing arrives early; message 2 first fails.
- Facts and evidence: tests 17 and 18 (test 17 delivers 1, 2, 3 in order; in test 18 message 2 is still the next key on Bob's old chain after the ratchet); `limits_check_output_v3.txt`.
- Script:
  > Next, we did not do the bonus. [point to the test] Test 17 is called shuffled, but delivers in order. Send message 2 first, and it fails.

### 3.4c Limit: government access
- Speaker: Hoàng · Time: 0:14 · Max words: 30
- On the slide: 1. Bob never checks `c_gov`, with the QTerminal run of `gov_check.py` on `v3` ("Bob reads: meet at the docks", "Government fails: ValueError MAC check failed"); 2. one key opens everything, with `gov_decrypt` lines 29 and 34 from the test file.
- Must say: the Q5 risks (criminals send junk, one stolen key opens everyone).
- Facts and evidence: `deliverables/slides/evidence/gov_check.py` (re-run of the H28 test on `v3`, 21/12); `gov_decrypt` in `tests/test_messenger.py`; handout Q5.
- Script:
  > And question 5: Bob never checks `c_gov`, so criminals fill it with junk: Bob reads, the government gets nothing. And one stolen government key opens everyone else's messages.

### 3.4d Open question: undo after a failed check?
- Speaker: Hoàng · Time: 0:15 · Max words: 30
- On the slide: "Now: Bob saves the new keys before the MAC check, so one forged message breaks the session." and a blue box: "Our open question. Should Bob undo the key changes when a message fails the check? And if he does, can an attacker then send forged messages for free, as often as they like? We have not tested it." No fix on the slide: it is a question.
- Must say: the open question, plainly; that we have not tested it.
- Facts and evidence: `limits_check_output_v3.txt`; `DECISIONS.md` "Chưa chốt".
- Script:
  > That leaves our open question. [point to the box] Should Bob undo the key changes when a message fails the check? And if he does, can an attacker then forge messages for free?

### 3.5 Closing
- Speaker: Hoàng · Time: 0:20 · Max words: 40
- On the slide: the SoICT closing photo (as in the template).
- Must say: where the evidence is; thank you; invite questions.
- Script:
  > Everything we showed is in the appendix: every prompt, the real experiment outputs, and our git log with dates and tags. Thank you for listening, and we are happy to take your questions.
