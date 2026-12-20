# Presenter script: Double Ratchet Chat

Slides: `presentation/slides/slides.pdf` (36 slides; slides 25–35 are the appendix and are not presented).
Time limit: 15 minutes. Target: 14 minutes, so there is one minute of slack.

| Part | Slides | Presenter | Time |
|:--|:--|:--|:--|
| Opening + Part 1: the problem | 1–7 | Nguyễn Hoài Anh | 3:30 |
| Part 2: the journey | 8–19 | Trần Nhật Uy | 6:30 |
| Part 3: the final solution | 20–24, 36 | Đặng Minh Hoàng | 4:00 |

How to read this script: plain text is what you say. Lines in *[brackets]* are cues (click, point). Do not read the slide aloud; the slide shows the evidence, you tell the story. If you run late, skip the lines marked *(optional)*.

---

## Opening and Part 1: Nguyễn Hoài Anh (about 3:30)

### Slide 1: Title (0:15)

Good afternoon. We are Uy, Hoài Anh and Hoàng. Our lab was to build a Signal-style chat client: every message is end-to-end encrypted with the Double Ratchet.

### Slide 2: Who did what (0:30)

I wrote the two key-derivation functions, `kdf_ck` and `kdf_rk`. Uy wrote the certificates and the session setup. Hoàng wrote the government copy, and then sending and receiving.

We all used AI: ChatGPT, Gemini and Claude. We did not hide it. Every prompt and answer is saved as its own file, 67 in total, and the appendix shows them word for word, with our experiment outputs and our git log.

### Slide 3: This talk in three parts (0:10)

I will explain the problem. Uy will show how we got to the solution, step by step. Hoàng will explain the final design and its limits.

### Slide 4: Section 1 *[click through]*

### Slide 5: The problem (0:50)

Alice and Bob chat through a server nobody trusts.

The attacker can read every ciphertext. They can change messages, replay them or send them to the wrong person. And the worst case: at some moment they steal every key on one phone.

So we want more than secrecy. If a phone is stolen today, yesterday's messages must stay secret: that is **forward secrecy**. And soon after the theft, the stolen keys must stop working: that is **break-in recovery**.

The lab adds a twist: the government must be able to read every message, without getting Alice's or Bob's own keys.

The hard part is this. Keys change on every message, but keys are never sent. Both phones must compute exactly the same key at exactly the same step, or nothing decrypts.

### Slide 6: The Double Ratchet in one picture (0:55)

*[point to the bottom chains]* Each message key `mk` comes from a chain. One KDF step gives the message key and the next chain key, and the old chain key is overwritten. A thief who gets today's chain key cannot go back to older keys. That gives forward secrecy.

*[point to the top row]* Every time someone replies, they make a new key pair. A Diffie-Hellman result goes into the root key, and that starts new chains. A thief does not know the new private key, so they are locked out again. That gives break-in recovery.

### Slide 7: What we had to decide before coding (0:40)

Before writing code we had to agree on five things. Each answer is one line in our `DECISIONS.md`. What each phone stores per contact: five values, named as in the Signal spec. How the first sender and receiver start. The argument order for `hkdf`, and the constants in the chain step. When the receiver does a DH ratchet: we got this one wrong first, and Uy will show it. And how the government gets its copy.

Uy will now show how we built it.

---

## Part 2: Trần Nhật Uy (about 6:30)

### Slide 8: Section 2 *[click through]*

### Slide 9: How we worked (0:30)

We planned in versions, from `v0`, the starter code, to `v3`, the full solution. Each task had its own branch and was merged by a pull request, so the git log is the real history. Every prompt is a file and every decision is a line. Experiments run on old versions with `git worktree`, so we can show what each version did.

### Slide 10: Our first version, v1 (0:30)

This is our first real code, `v1`. I asked Gemini what the certificate functions need. Then I wrote them: make a key pair, keep the private key, and check the CA's signature on `str(certificate)`. Session setup is in the same version: the first root key is a Diffie-Hellman of the two certificate keys.

Result: tests 1, 6 and 11 pass. The other fifteen crash, because sending is still empty.

### Slide 11: Version map (0:35)

Here is the whole journey. Each numbered arrow is one step slide. `fc6bee5` is a commit without a tag; we kept it because our experiments ran on it.

Two things changed from the plan. First, a dead end at the start, which is step 3. Second, the planned one-way chain version was skipped: we went straight to the full ratchet.

### Slide 12: Step 1, certificates (0:30)

Problem: test 6 checks the exact error text. I asked the AI to review my function. It found a typo, `isistance`, and that the message must end with an exclamation mark. A second review found that my session code used other variable names than my certificate code, so I renamed them. Result: tests 1, 6 and 11 pass.

### Slide 13: Step 2, the KDF chains (0:30)

This is Hoài Anh's step. She asked how KDF_RK and KDF_CK are computed. The message key uses `hmac_to_aes_key` with constant "1", and the next chain key uses `hmac_to_hmac_key` with constant "2". `hkdf` takes the DH output as input and the root key as salt, the same order as my session code.

Honestly, the test count did not move: nothing calls these functions yet. An extra copy without `self` stayed in the file; that is an open item.

### Slide 14: Step 3, a dead end (0:30)

Hoàng first let the AI write the whole government function in one go. Nobody could explain it line by line, and nothing was logged. So he deleted it and rewrote it from the handout, asking questions instead of asking for code. What we learned: code we cannot explain is worth nothing when half the grade is the oral defense.

### Slide 15: Step 4, a 64-byte key (0:40)

When Hoàng connected the government copy to sending, his experiment E04 failed: "Incorrect AES key length, 64 bytes".

The AI said `mk.hex()` turns 32 bytes into 64 hex characters, so we should encrypt the raw key. We did not just accept that. `lib.py` says the plaintext is a string, so we asked again. We read the library code: it only encodes when the input is a string, and bytes pass through. We checked: 32 bytes in, 32 bytes out.

After the fix, E04 prints "hello bob" and test 5 passes. 12 of 18 tests pass at this commit.

### Slide 16: Step 5, ratcheting on every message (0:40)

The remaining failures all had one thing in common. In E05, a copy of test 4, Bob's second message in a row failed with "MAC check failed".

The cause: the receiver compared the key in the header with its *own* public key. Those are two different people's keys, so they are never equal, and it ratcheted on every message. *[point to Before / After]* The fix is to compare with `DHr`, the last key we received, and store the new one. That is what the spec says in section 3.5.

After two lines, E05 works and all 18 tests pass.

### Slide 17: When the AI was wrong (0:40)

The AI also made mistakes, and here is how we caught each one. Its test scripts were too long to check, and when it made a short one, the script forgot to create a certificate and crashed. We found that by running it. It put a whole chat into one prompt file, against our rule. And a `DECISIONS.md` line it drafted says the `.hex()` bug was in pull request 5. `git show` on that tag proves it was not: the bug was only in the working copy.

Lesson: run what the AI writes, and check its claims against git and the library.

### Slide 18: Experiments (0:35)

This table is the journey in one view. Each row is a group of tests or an experiment, and each column a version. Certificates pass from `v1`. One exchange and the government copy pass at `fc6bee5`, after step 4. Several messages in a row pass only at `v3`, after step 5. The bottom line: 0, 3, 12, then 18 tests.

### Slide 19: How our prompts changed (0:30)

Our prompts changed too. On day one we asked "what should I do?". On day two we brought our own failing output and asked about one line. Later the same day we pushed back: "are you sure? The library says something else." That change is what we learned about working with AI.

Hoàng will now explain the final design.

---

## Part 3: Đặng Minh Hoàng (about 4:00)

### Slide 20: Section 3 *[click through]*

### Slide 21: Sending one message (1:00)

To send, I move my sending chain one step: that gives the message key `mk` and the next chain key.

*[point to gov_wrap]* For the government, I make a fresh key pair for this message only. A Diffie-Hellman with the government's public key gives a key `k`, and I encrypt `mk` with it. That is `c_gov`.

*[point to header]* The header carries my ratchet public key, the IV, and the government fields.

*[point to AES-GCM]* Then I encrypt the text with `mk`, and the whole header as associated data. The header is finished before encryption, so changing any field, even `c_gov`, makes decryption fail.

### Slide 22: Receiving one message (0:45)

To receive: if this is a new contact, start a session from the certificates. If the key in the header is different from the last one I received, do a DH ratchet: one root step gives the new receiving chain, then I make a new key pair and a second root step gives my new sending chain. Then one chain step gives `mk`, and I decrypt.

*[point to the table]* Per contact we store only these five values, however many messages there are, so storage does not grow.

### Slide 23: Why each part is there (0:55)

The way to check that each part is needed: remove it, and see what breaks.
- Without the CA signature, Mallory can swap in her own key: test 6.
- Without overwriting chain keys, a stolen phone opens old messages: no forward secrecy.
- Without a new key pair on each reply, a stolen phone keeps working: no break-in recovery.
- Without the header as associated data, a changed header goes unnoticed.
- Because the chain moves on, a replayed message does not decrypt again: test 7.
- Because the root key comes from both certificates, a message for Claire cannot be read by Alice: test 8.
- And a fresh government key pair per message means one leaked `k` opens only one message.

### Slide 24: Limits and open questions (1:00)

Our solution has limits, and we tested them; the outputs are in the appendix.

First, one forged message breaks the session. We change the state before we decrypt. A fake ratchet key in a header makes that message fail, and every later one too. The fix is to work on a copy of the state and keep it only if decryption succeeds.

Second, there are no skipped message keys, so a message that arrives early fails. Tests 17 and 18 still pass, because they deliver in an order our code can handle.

Third, question 5. The receiver never checks `c_gov`, so two criminals can put random bytes there and still chat. We showed this with a modified client. For everyone else, one government private key opens every message ever sent: one leak undoes forward secrecy for every user.

*(optional)* Left for `v4`: one copy of each KDF function, and confirming the constants.

### Slide 36: Thank you (0:20)

The appendix has every prompt we used, the real experiment outputs, and the git log with tags and dates. Thank you. We are happy to take questions.

---

## Notes for questions (all three)

- Do not read from the appendix slides; jump to them only if asked. The prompt slides are 26–30, experiment outputs 31–33, the git log 34–35.
- Anyone may be asked about anyone's code. Before the talk, each person should be able to explain on their own: the session setup (slide 7), the 64-byte bug (slide 15), the `DHr` fix (slide 16), and the forged-key limit (slide 24).
- To show a version live: `git worktree add ../ratchet-v3 v3`, then `cd ../ratchet-v3/tests && python3 test_messenger.py`.
