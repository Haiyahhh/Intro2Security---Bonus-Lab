# Uy's slides (2.1–2.6): where each image comes from

All images are real screenshots taken by Hoàng on 21/12, then cropped and boxed in red with ImageMagick. Nothing is generated. Old versions were checked out with `git worktree add ../ratchet-<tag> <tag>` (WORKFLOW.md).
- Terminal output: `qshot.sh` types the command into a new QTerminal window (Hoàng's terminal, interactive zsh, real Kali prompt) and captures it.
- Source code: `sshot.sh` opens the real file in Sublime Text and captures the window.

| Slide image | Original here | How |
|:--|:--|:--|
| `images/s21_pr_merges.png` (2.1) | `raw_pr_merges.png` | `git log --oneline --merges main \| grep 'pull request'`, QTerminal (zsh) in the repo, by `qshot.sh` |
| `images/s23_v1_code.png` (2.3) | `raw_v1_code_sublime.png` | `~/Documents/ratchet-v1/src/messenger.py` (tag `v1`) in Sublime Text; four crops of that one screenshot (lines 38, 49–51, 55, 68–70; docstrings and the `isinstance` check cut, so the code is large enough for the projector), stacked with white gaps |
| `images/s24_v0_tests.png` (2.4b) | `raw_v0_tests.png` | QTerminal in `~/Documents/ratchet-v0/tests`: `python3 test_messenger.py 2>&1 \| grep -E 'Test passed\|^Ran\|^FAILED\|^OK'` |
| `images/s24_v1_tests.png` (2.4b) | `raw_v1_tests.png` | same, in `ratchet-v1/tests` |
| `images/s25_v2_tests.png` (2.5) | `raw_v2_tests.png` | same, in `ratchet-v2/tests`; cut to the command and the result lines, 520 px wide |

Typed text on the slides, checked word for word:
- 2.4a Before/After: from the AI's answers in `prompts/Uy/U07.md` (`isistance`, missing `!`) and `prompts/Uy/U16.md` (`self.eg_key_pair`, `["public"]`). `git log --all -S` finds none of these strings in any commit: they were fixed before committing.
- 2.5 code: `git show v2:src/messenger.py`, lines 38, 50–51, 54–56.
- 2.5 prompt: `prompts/Hoai Anh/A05.md`. 2.4a prompt: `prompts/Uy/U07.md`. 2.6 prompt: `prompts/Planning Prompts/P08.md`; why the first version was not used: `DECISIONS.md` 2026-12-19 (Hoàng, rewrite `gov_wrap`).
- 2.2 version map (TikZ): dates from `git log -1 --format=%ad <tag>` for each tag; tests passed per tag: `deliverables/slides/evidence/E01_tests_<tag>.txt` (0, 3, 3, 3, 12, 18). `v2.1` is the merge commit of PR #5 (21/12 00:17); the `gov_wrap` code in it was committed on 20/12 (`55e4d91`). "Planned, skipped": `DECISIONS.md` table "Chênh lệch giữa kế hoạch và repo", row 2.
