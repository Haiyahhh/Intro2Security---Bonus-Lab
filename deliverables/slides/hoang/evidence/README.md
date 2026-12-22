# How the slide images were made (21/12)

All images in `../images/` are real screenshots, cropped, with red rectangles drawn on top by ImageMagick (`magick in.png -stroke '#FF3030' -strokewidth 3 -fill none -draw "rectangle x1,y1 x2,y2" -crop WxH+X+Y out.png`). Nothing is generated.

| Slide image | Source |
|:--|:--|
| `s27a_send_comments.png` | `raw_send_comments_sublime.png`: Hoàng's own Sublime Text screenshot of `send_message` (21/12), comment lines boxed |
| `s27c_keyerror.png` | `experiments/E02_send_message/test1_res.png` |
| `s27d_fix1_not.png`, `s27f_fix2_brackets.png` | crops of `raw_send_comments_sublime.png` (the fixed lines), fix boxed |
| `s27e_attrerror.png` | `experiments/E02_send_message/test2_res.png` |
| `s27d_header.png` | `experiments/E02_send_message/test3_res.png` |
| `s28a_64bytes.png` | `experiments/E04_government_wrap/test1_res.png` (last 6 lines) |
| `s28c_hellobob.png` | `experiments/E04_government_wrap/test2_res.png` |
| `s29a_mac.png` | `experiments/E05_conversation/test2_res.png`; three crops (the prompt and the two `True`, the failing call, the `ValueError` line), the middle of the traceback cut, stacked with white gaps, 640 px wide |
| `s29c_true.png` | `experiments/E05_conversation/test3_res.png`; prompt line, command and the three `True`, cut to 530 px wide |
| `s27b_crash_rerun.png` | `raw_crash.png`: QTerminal (zsh), typed in `deliverables/slides/hoang/evidence`: `python3 E02_without_line17.py ~/Documents/ratchet-v3/src` (E02 with line 17 `alice.generate_certificate("alice")` deleted; `ratchet-v3` = `git worktree add ../ratchet-v3 v3`). The original crash (H21) happened only inside Claude's session, so this is a re-run. Two crops: the prompt and the command, then the last frame of the traceback and the `TypeError`, 745 px wide. |
| `s28b_lib.png` | `raw_lib_sublime.png`: `src/lib.py` opened in Sublime Text at line 92; two crops of that one screenshot (line 81, lines 98–103) stacked with a white gap, cut to 560 px wide |
| `s29b_wrong_dhs.png` | `raw_recv_v22_sublime.png`: `~/Documents/ratchet-v2.2/src/messenger.py` (`git worktree add --detach ../ratchet-v2.2 v2.2`; Sublime's status bar shows `fc6bee57`) opened in Sublime Text at line 196; two crops (line 194, lines 197–199) stacked with a white gap, line 198 boxed |
| `s29c_diff.png` | `raw_diff_sublime.png`: `22f99d1.diff` (= `git --no-pager show --format='%h %s' 22f99d1 -- src/messenger.py`) opened in Sublime Text, two crops (diff lines 27–32 and 39–43) stacked with a white gap, 700 px wide |
| `s34_limits.png` | `raw_limits.png`: QTerminal (zsh), typed in `deliverables/slides/evidence`: `python3 limits_check.py ~/Documents/ratchet-v3/src` (same output as `../../evidence/limits_check_output_v3.txt`) |
| `s34a_state_first.png` | `raw_recv_v3_sublime.png`: `~/Documents/ratchet-v3/src/messenger.py` (`git worktree add --detach ../ratchet-v3 v3`; status bar `1a8c97fb`) in Sublime Text at line 205; four crops (lines 197, 206–210, 213–214, 217), right side cut at 560 px |
| `s34b_test17.png` | `raw_test17_sublime.png`: `tests/test_messenger.py` in Sublime Text at line 422; three crops (lines 412, 416, 423–433) |
| `s34b_x2_first.png` | `raw_limits.png` (as `s34_limits`): the prompt and the `x2 before x1` line |
| `s34c_gov_check.png` | `raw_gov_check.png`: QTerminal (zsh), typed in `deliverables/slides/evidence`: `python3 gov_check.py ~/Documents/ratchet-v3` (re-run of the H28 test; same output as `../../evidence/gov_check_output_v3.txt`) |
| `s34c_gov_decrypt.png` | `raw_govdecrypt_sublime.png`: `tests/test_messenger.py` in Sublime Text at line 33; two crops (lines 29 and 34), cut to 480 px |

How the screenshots were taken (21/12, retaken after Hoàng's review, H71):
- **Terminal output**: `qshot.sh` opens a new window of Hoàng's own terminal (QTerminal, interactive zsh with the normal Kali prompt), types `source .venv/bin/activate; clear` and then the command with `xdotool` as keystrokes, presses Enter, and captures the window with `import -window`. The prompt in the picture is the real zsh prompt. (`clear` also removes the start-up lines, which show a private email address.)
- **Source code**: `sshot.sh` opens the real file in a new Sublime Text window at a line, captures it, and closes that window.
- An earlier version of these 4 images came from a plain `xterm` whose prompt line was printed by our script; they were replaced because the prompt was not a real one.
