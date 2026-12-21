# Part 1: Understand the problem + start of Part 2

- Writer and speaker: **Nguyễn Hoài Anh**
- Time: **3:40** (5 slides: 1.1–1.3, then 2.1–2.2). Max total: about 430 words.
- Goal of this part: the audience knows what we protect, from whom, why it is hard, and what we had to decide before coding. Explain in your own words, not the handout's. Then open Part 2: how we worked, and the version map that Uy walks through.
- Sources: `docs/Lab-Double-Ratchet-Chat.md` (Background, Government access), Signal spec sections 1–3, `DECISIONS.md` (2026-12-19), your prompts `A01–A05`.

Rules: see `README.md`. Fill in only the `Script:` lines. For 2.1 and 2.2, also read `WORKFLOW.md` and the `DECISIONS.md` table "Chênh lệch giữa kế hoạch và repo".

---

*(The opening slides 0.1–0.3 are Hoàng's. He ends with: "Hoài Anh will start with the problem." Then the part divider slide "1 Understand the problem": no script, just click.)*

### 1.1 The problem
- Speaker: Hoài Anh · Time: 0:55 · Max words: 110
- On the slide: four labelled rows, as in the template: **Protect** / **Attacker can** / **Goal** / **Hard part**, plus **Twist** (the government).
- Must say:
  - Protect: chat messages between two people, sent through a server nobody trusts.
  - The attacker can read every ciphertext, change, replay or redirect messages, and steal every key on one phone at some moment.
  - Goal: secrecy and integrity for each message, plus **forward secrecy** and **break-in recovery**. Define both in one sentence each.
  - Twist: the government must be able to read every message.
  - Hard part: keys change on every message but are never sent, so both phones must compute the same key at the same step.
- Facts and evidence: handout "Background"; tests 7 (replay) and 8 (wrong recipient).
- Script:
  > (write here)

### 1.2 The Double Ratchet in one picture
- Speaker: Hoài Anh · Time: 0:55 · Max words: 110
- On the slide: figure. Top row: the root chain (RK → KDF_RK → RK' → KDF_RK → RK''), with a DH result going into each KDF_RK. Below: a receiving chain and a sending chain (CK → KDF_CK → mk + next CK).
- Must say:
  - The symmetric ratchet: one KDF_CK step per message, and the old chain key is overwritten. This gives forward secrecy.
  - The DH ratchet: a new key pair on each reply feeds new randomness into the root key and starts new chains. This gives break-in recovery.
  - Use `[point to ...]` cues for the two rows.
- Facts and evidence: your prompts A02 (KDF chain example), A03 (what a chain key is), A05; Signal spec sections 2.2–2.4 and 3.
- Script:
  > (write here)

### 1.3 What we had to decide before coding
- Speaker: Hoài Anh · Time: 0:40 · Max words: 80
- On the slide: table Question / Our answer (from `DECISIONS.md`), five rows.
- Must say: the five questions, briefly; each answer is one line in `DECISIONS.md`. Mention that the fourth one was wrong at first, and that Uy will show it.
- Facts and evidence (the five rows):
  1. State per contact: `DHs, DHr, RK, CKs, CKr` (Signal spec section 3.2).
  2. Session start: `RK0 = DH(own cert key, peer cert key)`; the first sender makes a new key pair and does one root step.
  3. `hkdf(dh_out, RK, "ratchet")`; KDF_CK constants `"1"` for the message key and `"2"` for the next chain key.
  4. The receiver does a DH ratchet when the key in the header differs from `DHr` (we got this wrong first: Part 2, step 5).
  5. The government copy: a fresh pair (r, g^r) per message; `mk` is encrypted under DH(r, government key).
- Script:
  > (write here)

---

*(Part divider slide "2 The journey to the solution": no script, just click. You keep speaking.)*

### 2.1 How we worked
- Speaker: Hoài Anh · Time: 0:30 · Max words: 60
- On the slide: five bullets. A plan with versions (P01) · one branch per task, merged by pull request with merge commits · every prompt is a file · every decision is a line in `DECISIONS.md` · experiments run on old tags with `git worktree`.
- Must say: why each habit matters for the evidence. The git log is the real history; experiments can be rerun on old versions.
- Facts and evidence: `WORKFLOW.md`, `DECISIONS.md` (2026-12-19 lines), P01, P11, P13.
- Script:
  > (write here)

### 2.2 Version map
- Speaker: Hoài Anh · Time: 0:40 · Max words: 80
- On the slide: v0 → v1 → v2 → v2.1 → v2.2 → v3, with dates and five numbered arrows (one per step slide), plus a dashed side box for the dead end (`gov_wrap` written by AI alone).
- Must say: each numbered arrow is one step slide. `v2.2` was tagged after the fact (commit `fc6bee5`), because our experiments ran on it and it shows the state between steps 4 and 5. Two changes from the plan: the dead end (step 3), and the planned one-way-chain `v2` was skipped.
- Facts and evidence: tags v0 17/12, v1 19/12, v2 20/12, v2.1 21/12 00:17, v2.2 20/12, v3 20/12. `DECISIONS.md` table rows 1–3 and 5.
- Script:
  > (write here)
- **Last line (keep word for word):** "Uy will now walk through these steps, starting with our first version."
