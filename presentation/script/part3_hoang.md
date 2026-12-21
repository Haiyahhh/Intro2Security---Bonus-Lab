# Opening + end of Part 2 + Part 3: The final solution + closing

- Writer and speaker: **Đặng Minh Hoàng**
- Time: **0:45** opening (0.1–0.3) + **1:55** end of Part 2 (2.9–2.11) + **4:00** Part 3 (3.1–3.5) = **6:40**. Max total: about 800 words.
- Goal: open the talk as group lead (who we are, who did what, the plan of the talk); then show that we understand every part of the final design (`v3`) and its limits.
- Sources: `src/messenger.py` at tag `v3`, `DECISIONS.md`, H12, H25, H28, `presentation/slides/evidence/limits_check_output_v3.txt`.

Rules: see `README.md`.

---

## Opening

### 0.1 Title
- Speaker: Hoàng · Time: 0:15 · Max words: 30
- On the slide: "Double Ratchet Chat"; subtitle "How we built a Signal-style end-to-end encrypted messenger"; the three names; course name (on the SoICT title banner).
- Must say: greeting; who we are; what we built, in one sentence.
- Facts and evidence: names: Trần Nhật Uy, Nguyễn Hoài Anh, Đặng Minh Hoàng.
- Script:
  > Good afternoon. We are Uy, Hoài Anh and Hoàng. In this lab we built a Signal-style chat client, where every message is end-to-end encrypted with the Double Ratchet.

### 0.2 Who did what
- Speaker: Hoàng · Time: 0:20 · Max words: 45
- On the slide: table Member / Wrote / AI tool / Presents; one line: "70 prompt files, all in the appendix" (count again before the talk).
- Must say: who wrote which functions; everyone used AI and every prompt is logged; the appendix has the evidence.
- Facts and evidence: Hoài Anh: `kdf_ck`, `kdf_rk` (ChatGPT). Uy: certificates and session setup (Gemini). Hoàng: `gov_wrap`, `send_message`, `receive_message`, experiments (Claude). Prompt files on 20/12: P01–P16, U01–U18, A01–A05, H01–H31 (70).
- Script:
  > Hoài Anh wrote the key-derivation functions. Uy wrote the certificates and the session setup. I wrote the government copy, sending and receiving. We all used AI, and we logged every prompt and answer, seventy files. They are in the appendix.

### 0.3 This talk in three parts
- Speaker: Hoàng · Time: 0:10 · Max words: 25
- On the slide: 1. Understand the problem (Hoài Anh) · 2. The journey (Hoài Anh, Uy) · 3. The final solution (Hoàng).
- Must say: the three parts and who presents each.
- **Last line (keep word for word):** "Hoài Anh will start with the problem."
- Script:
  > Hoài Anh explains the problem, Uy shows our journey, and I explain the final design. Hoài Anh will start with the problem.

---

## End of Part 2

*(Uy ends with: "Hoàng will now show where the AI was wrong, and what our experiments showed.")*

### 2.9 When the AI was wrong, and how we found out
- Speaker: Hoàng · Time: 0:45 · Max words: 90
- On the slide: table AI mistake / How we found it / Evidence, with three rows, plus one lesson line.
  1. Its test scripts were long; the "short" one forgot `generate_certificate`. We could not tell what they proved; running the short one crashed it. (H20, H21)
  2. It put a whole chat into one prompt file. We checked it against our rule: one prompt and answer per file. (P13)
  3. A `DECISIONS.md` line it drafted said the `.hex()` bug was in PR #5. `git show v2.1:src/messenger.py` has no `.hex()`. (step 4, A3; corrected in `DECISIONS.md`)
- Must say: how each one was caught. Lesson: run what the AI writes, and check its claims against git and the library.
- Script:
  > The AI also made mistakes, and we caught each one by checking. [point to row 1] Its test scripts were too long to check, and the short one it wrote crashed: it forgot to create a certificate. We found that by running it. [row 2] It put a whole chat into one prompt file, against our rule. [row 3] And a line it drafted for DECISIONS.md said the `.hex()` bug was in pull request 5. `git show` on that tag proves it was not; we corrected it. Lesson: run what the AI writes, and check its claims.

### 2.10 Experiments: which step fixed what
- Speaker: Hoàng · Time: 0:35 · Max words: 70
- On the slide: ✓/✗ table. Rows are test groups and experiments; columns v0, v1, v2, v2.1, v2.2, v3; bottom row "tests passed": 0, 3, 3, 3, 12, 18. A footnote under the "Tests 17, 18" row: "bonus not done; these tests never deliver a message early (see 3.4)".
- Must say: read the table as a story, and connect each jump to a step: certificates from v1 (step 1); one exchange and the government copy at v2.2 (step 4); several messages in a row only at v3 (step 5). Then point at the "Tests 17, 18" row: we did not do the bonus, yet they pass at v3. Say one sentence that you will explain why in the limits (3.4).
- Facts and evidence: `presentation/slides/evidence/E01_tests_*.txt`, `E04_*`, `E05_*`; `DECISIONS.md` table row 11; the roadmap predicted that 17 and 18 could pass without the bonus.
- Script:
  > This table is the journey in one view. [point down the columns] Certificates pass from v1, after step 1. One exchange and the government copy pass at v2.2, after step 4. Several messages in a row pass only at v3, after step 5. [point to the row for tests 17 and 18] We did not do the bonus, yet tests 17 and 18 pass. I will explain why in the limits.

### 2.11 How our prompts changed
- Speaker: Hoàng · Time: 0:35 · Max words: 70
- On the slide: three columns, each with a quoted prompt. Day 1 "what do I do?" (U01) · Day 2 "here is our failure" (H22) · Day 2 "are you sure?" (H24).
- Must say: we moved from asking for a plan, to debugging with our own output, to challenging the answer.
- Script:
  > Our prompts changed too. On day one, Uy asked the AI what order to do his task in. On day two, I pasted our own traceback and asked about one line. Later that day I pushed back: the library says the plaintext is a string, are you sure? We went from asking for a plan, to debugging with evidence, to checking the answer. Now, the final design.

---

## Part 3

*(Part divider slide "3 The final solution": no script, just click.)*

### 3.1 Final design (v3): sending one message
- Speaker: Hoàng · Time: 1:00 · Max words: 120
- On the slide: figure. CKs → KDF_CK → mk + next CKs; mk → gov_wrap (new pair (r, g^r), k = HMAC(DH(r, gov key)), c_gov = AES-GCM_k(mk)) → header {public_key = DHs, receiver_iv, v_gov, c_gov, iv_gov}; mk + plaintext + header (as AD) → AES-GCM → send (header, ciphertext). One line: "The header is complete before encryption, so every header field is authenticated."
- Must say: the order of the steps, and why the header must be finished before encrypting.
- Facts and evidence: `send_message` and `gov_wrap` in `src/messenger.py`; test 5; H12, H17.
- Script:
  > To send, I move my sending chain one step. That gives the message key, `mk`, and the next chain key. The old one is gone. [point to gov_wrap] For the government, I make a new key pair for this message only. A Diffie-Hellman with the government's public key gives a key `k`, and I encrypt `mk` with it. That is `c_gov`. [point to header] The header carries my ratchet public key, a fresh IV, and the government fields. [point to AES-GCM] Then I encrypt the text with `mk`, and I pass the whole header as associated data. The header is finished before encryption, so changing any field, even `c_gov`, makes decryption fail.

### 3.2 Final design (v3): receiving one message
- Speaker: Hoàng · Time: 0:45 · Max words: 90
- On the slide: four numbered steps (start a session if needed · DH ratchet if the header key ≠ DHr · KDF_CK → mk · AES-GCM decrypt with AD = str(header)), and a small table of the five state values.
- Must say: when the DH ratchet happens and what it changes; that storage does not grow.
- Facts and evidence: `receive_message` in `src/messenger.py`; H18, H25; `DECISIONS.md` 2026-12-20 (ratchet only when the key differs from `DHr`).
- Script:
  > To receive: if Bob is a new contact, I start a session from our certificates. If the key in the header is different from the last one I received, `DHr`, I do a DH ratchet. One root step gives my new receiving chain. Then I make a new key pair, and a second root step gives my new sending chain. Then one chain step gives `mk`, and I decrypt. [point to the table] For each contact we keep only these five values, however many messages we send, so storage does not grow.

### 3.3 Why each part is there: remove it, and what breaks?
- Speaker: Hoàng · Time: 0:55 · Max words: 110
- On the slide: table Part / Without it, seven rows: CA signature · KDF chain, old key overwritten · new DH pair on every reply · AD = str(header) · chain moves on after each message · root key from both certificates · fresh (r, g^r) per message.
- Must say: the "remove it" test, applied to each row, tied to a test number where there is one.
- Facts and evidence: tests 6, 7, 8; handout questions Q2 and Q4.
- Script:
  > Remove each part, and see what breaks. [point row by row] Without the CA signature, Mallory swaps in her own key: test 6. Without overwriting chain keys, a stolen phone opens old messages: no forward secrecy. Without a new key pair on every reply, a stolen phone keeps working: no break-in recovery. Without the header as associated data, changes to it go unnoticed. Because the chain moves on, a replayed message does not decrypt again: test 7. Because the root key comes from both certificates, Alice cannot read a message meant for Claire: test 8. And a fresh government key pair per message means one leaked `k` opens only one message.

### 3.4 Limits and open questions
- Speaker: Hoàng · Time: 1:00 · Max words: 120
- On the slide: five bullets. One forged message breaks the session · no out-of-order delivery (tests 17, 18 pass anyway: they never deliver a message early) · government access (Q5) · left for v4 · open question: roll back state after a failed decryption?
- Must say: the tested limits, each with its evidence; the Q5 risks.
- Facts and evidence: `limits_check_output_v3.txt` (a forged header key: every later message fails; a changed ciphertext: later messages still work; message 2 before message 1 fails); tests 17 and 18 (test 17 delivers 1, 2, 3 in order; in test 18 message 2 is still the next key on Bob's old chain after the ratchet); H28 (a client with a fake `gov_wrap`: Bob reads, the government gets "MAC check failed"); `DECISIONS.md` "Chưa chốt".
- Script:
  > We tested our limits; the outputs are in the appendix. First, one forged message can break a session: we change the state before we decrypt, so a fake ratchet key in a header breaks that message and every later one. The fix is to work on a copy of the state. Second, we did not do the bonus. Tests 17 and 18 still pass, because they never deliver a message before an earlier one. In our own test, message 2 before message 1 fails. Third, question 5: Bob never checks `c_gov`, so criminals can put random bytes there and still chat. And one government key opens every message ever sent. Open question: does rolling back the state open new attacks?

### 3.5 Closing
- Speaker: Hoàng · Time: 0:20 · Max words: 40
- On the slide: the SoICT closing photo (as in the template).
- Must say: where the evidence is; thank you; invite questions.
- Script:
  > The appendix has every prompt we used, the real experiment outputs, and our git log with tags and dates. Thank you for listening. We are happy to take your questions.
