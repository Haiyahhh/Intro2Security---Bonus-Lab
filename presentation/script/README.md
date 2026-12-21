# Presentation script: skeleton and rules

The talk is 15 minutes, in three parts. Each member writes the script for their own part, slide by slide, in their own file. Once all three parts are in, Hoàng and Claude generate the slides from these files, so every slide has the same style and format.

Speakers switch only 3 times: Hoàng → Hoài Anh → Uy → Hoàng.

| Order | Speaker | File | Slides | Time |
|:--|:--|:--|:--|:--|
| 1 | Đặng Minh Hoàng | `part3_hoang.md` | Opening 0.1–0.3 | 0:45 |
| 2 | Nguyễn Hoài Anh | `part1_hoai-anh.md` | Part 1: 1.1–1.3; Part 2 start: 2.1 How we worked, 2.2 Version map | 3:40 |
| 3 | Trần Nhật Uy | `part2_uy.md` | Part 2: 2.3 First version – 2.8 Step 5 | 3:50 |
| 4 | Đặng Minh Hoàng | `part3_hoang.md` | 2.9 When the AI was wrong, 2.10 Experiments, 2.11 How our prompts changed; Part 3: 3.1–3.5 | 5:55 |

The total is 13:50, leaving about 1 minute of slack. The structure follows `docs/work-process-slides-template.pdf`. The appendix (A1 prompts, A2 experiment outputs, A3 git log) is built by Hoàng and is not presented.

## What to write

Each slide in your file already has a block like this:

```markdown
### 2.4 Step 1: certificates (v0 → v1)
- Speaker: Uy · Time: 0:30 · Max words: 65
- On the slide: ...        ← fixed by the skeleton; tells us what to draw
- Must say: ...            ← the points your script has to cover
- Facts and evidence: ...  ← use these; do not invent others
- Script:
  > (write here)
```

Only fill in the `Script:` line. If you think "On the slide" or "Must say" should change, write a note under the slide starting with `NOTE:`, and do not change the line itself. We will decide together, so the slides stay consistent.

## Format rules (same for all three parts)

1. **English, spoken style.** Short sentences, one idea each. Say "we", not "the group".
2. **Stay under "Max words".** We speak about 130 words a minute; the limits already include time for clicks and pointing.
3. **Do not read the slide.** The slide shows the evidence (code, tables, outputs); the script tells the story around it.
4. **Cues in brackets.** Write actions as `[click]`, `[point to the table]`, `[pause]`. They are not spoken.
5. **Name evidence by its ID**, for example "prompt H25" or "experiment E05", so the audience can find it in the appendix.
6. **Only true facts.** Use what is in the "Facts and evidence" line, the `prompts/` files, `DECISIONS.md` and the git log. If you are not sure, ask in the group chat.
7. **Keep the handover lines.** The last line before each change of speaker is given (marked "keep word for word"). Keep it so the parts join smoothly.
8. **Explain your teammate's work too.** Uy's slides cover code written by all three of us. In the oral defense anyone can be asked about any step, so read the prompt files your step cites.

## Slide format (for the generation step; nothing to do for writers)

- White slides with a large centred title; the red SoICT banner on the title slide and the SoICT photo on the closing slide, as in the template.
- Part divider slides: a red number above the part title. They have no script.
- Step slides all use one layout: Problem / Prompt / AI said / We did / Result. A dead end uses Idea / Problem / Prompt / We did / Learned.
- Journey slides show a small version bar at the bottom right (`v0 v1 v2 v2.1 v2.2 v3`) with the current version highlighted.
- Text at least 11 pt, tables 10 pt, code 9 pt. ✓ and ✗ for results, so they read without colour.

## Facts everyone should know

- Versions: `v0` starter code (17/12) → `v1` certificates and session setup, tests 1, 6, 11 → `v2` `kdf_ck`, `kdf_rk`, still 1, 6, 11 → `v2.1` `gov_wrap` on its own, still 1, 6, 11 → `v2.2` (commit `fc6bee5`, tagged after the fact) send/receive, 12 of 18 tests → `v3` the 16 required tests, plus 17 and 18.
- Planned but skipped: a `v2` with a one-way chain only (tests 2, 3, 9).
- **Bonus not done, yet tests 17 and 18 pass at `v3`.** Their names say "shuffled", but no message ever arrives before an earlier message from the same chain: in test 17 Bob receives 1, 2, 3 in order; in test 18 message 2 comes after a DH ratchet, but it is still the next key on Bob's old receiving chain. A real out-of-order case (message 2 before message 1) fails on `v3` (`presentation/slides/evidence/limits_check_output_v3.txt`). Say it this way; never claim we did the bonus.
- Real test runs on every version are in `presentation/slides/evidence/E01_tests_<tag>.txt`.
- AI tools: Uy used Gemini (Antigravity), Hoài Anh used ChatGPT, Hoàng used Claude. Planning prompts `P01–P16` were also done with Claude.
