# How to make our slides

Rules for every slide in our deck (Uy, Hoài Anh, Hoàng). They come from Hoàng's review of his own part (prompts H47–H65). The reference deck is Hoàng's part (`hoang/`): follow its look.

**Files.** `preamble.tex` is shared by every deck (packages, colours, macros); never copy it, `\input` it. Each member's slides are in `<member>/part.tex` (Hoàng: `hoang/opening.tex`, `hoang/part.tex`, `hoang/appendix.tex`), with images in `<member>/images/` (file names must not clash across members) and originals in `<member>/evidence/`. `<member>/slides.tex` builds one part alone; **`slides.tex` (this folder) is the whole deck we hand in**: opening → Hoài Anh → Uy → Hoàng → appendix.

The lab template (`docs/work-process-slides-template.pdf`) sets what we hand in: **one `slides.pdf`** with the three parts (the problem, the journey, the final solution) and the appendix (A1 prompts, A2 experiments, A3 git log). "Not in the PDF = did not happen."

---

## 1. Honesty first (non-negotiable)

1. **Every image is a real screenshot, cropped.** Never generate, redraw or render an image from text, even if it is based on real code or real output. A generated image counts as dishonest and is forbidden.
   - Experiment output: use the screenshots in `experiments/E0x_*/test*_res.png`.
   - Anything else (a re-run, a library function, a git diff, a code view): run the real command in a real terminal (or open the real file in the editor) and take a screenshot. See section 6.
   - If an output is re-made later (the original only existed in someone's session), the caption must say so: "Re-run on 21/12 …".
2. **Typed code (Before / After lines) must be copied word for word** from the real code, the git history or the prompt logs. Check it against the source: our first "After" line `if name not in self.conns:` was wrong; the real line is `if name not in self.conns.keys():`.
3. **The story follows the real order**, as the prompt timestamps and the git log show. Do not reorder slides if that would tell a history that did not happen (e.g. a fix shown before the bug it came after). If you want a different order, check the logs first.
4. **Own the mistakes.** If the AI warned us and we ignored it, or the failure was ours, say so. A1 shows the teacher the full prompts anyway.

## 2. Structure of the deck

- **Title slide**: SoICT title banner (`images/soict-title.jpg`), title, subtitle, the three names, course, group.
- **"Who did what"**: a table with two columns only, **Member | Wrote**.
  - Order the members by when their work entered the repo (version order: Uy v1, Hoài Anh v2, Hoàng v2.1–v3), and inside a row, order the functions the same way.
  - No "AI tool" column, no "Presents" column (the audience cannot know what "steps 1–3" means).
  - Last bullet, exactly: "We recorded every prompt and answer, with a total of **N files**." Count the files in `prompts/` again before the talk.
- **"This talk in three parts"**: each part with its speakers next to the title, and one line under it saying what it contains, **as nouns**, separated by `·`. Say literally what we will talk about, e.g. "Threat model and goals · Double Ratchet overview · design decisions". No sentences like "What we protect and from whom…".
- **A section divider before every section.** Simple: the part in red on top, the section name large under it. Nothing else: no progress bar, no list of other sections (it breaks once the three parts are merged).
- **Closing slide**: SoICT closing photo (`images/soict-end.jpg`).
- **Appendix** after the closing slide (section 8).

## 3. Names, labels and titles

- **Part names are always written in full**: "Part 2: The Journey", "Part 3: The Final Solution". A bare "Part 2" over "send_message function" makes people think send_message *is* part 2.
- **Section names are short and plain**: a function name or a noun. Good: `send_message function`, `Government copy`, `receive_message function`, `Recap`, `Final design`, `Limits`, `AI failure`. Bad: "How I started sending and receiving", "The AI's experiment crashed, and why".
- **No step numbers anywhere** ("Step 1", "Step 4a", numbered arrows): sections are named by what they are (`Certificates`, `KDF chains`, `send_message function`). More generally, no label that the deck does not explain. Version names (v1, v2.2, v3) are fine because the version map slide explains them.
- **Call the AI "the AI" on the main slides.** No model or product names (Claude, Gemini, ChatGPT) there; the script can name them. The appendix names the tool and model (the template does).
- **Bug sections use one title pattern**, the same in every section:
  - `Bug: …` → `Debug: …` (only if there is a separate debugging slide) → `Fix: …`
  - Number them when a section has more than one bug: `Bug 1: KeyError`, `Fix 1: the missing "not"`, `Bug 2: …`, `Fix 2: …`.
  - `AI failure: …` only when the AI really was wrong (its test script crashed). When the AI was right, or the mistake was ours, do not call it an AI failure.
  - Use "Debug", not "Cause", for the slide where we track the problem down.
- **Each bug gets its own slides**: at least one slide for the bug and one for its fix.

## 4. What goes on a slide

- **Few words, but not none.** A title, the image or table, and one or two short lines that say what to look at. The script carries the story.
- **No codes for the audience.** Prompt IDs (H22), experiment IDs (E04), file names and commit hashes do not go on the main slides, not even small in a corner. If a source is needed, write it in the caption under the image ("Our short send experiment, first run (20/12)"). The IDs live in the script's "Facts and evidence" line and in the appendix.
- **One idea per slide; a step may take 1–3 slides** (e.g. problem / debug / fix), each with at most one main image.
- **Parallel topics get parallel slides.** Sending and receiving each have a "steps" slide (numbered list + a small table) and a "data flow" slide (diagram) with the same layout. Do not give one a diagram and the other only bullets.
- **The script follows the slides.** When a slide is split, split its script block the same way (2.7d → 2.7d/e/f), keep the speaker's own words, and keep the total time.

## 5. Layout

- 16:9 beamer, white background, centred title (`\LARGE`, normal weight).
- **Top-left corner**: small grey part label, `Part 2: The Journey · send_message` (`\setpart{…}`); the dividers set it too.
- **Bottom-right corner**: page number `n / N`.
- **Nothing outside the slide.** Keep the margins (0.8 cm), never let text or a diagram run off an edge, never let text touch the page number.
- **Never use beamer's `shrink`.** It scales the content and pushes it off-centre. Make the slide fit instead: a smaller font size (`\footnotesize`, `\scriptsize`), tighter lists (`\setlength{\itemsep}{0pt}`), shorter wording, or split it into two slides.
- **Tables full width (`tabularx` with `\linewidth`) so they sit centred**; paragraphs stay inside the margins.
- Diagrams in TikZ use the shared styles `box`, `kdf`, `arr`; if a diagram is too wide, move the nodes closer, do not let it overflow.
- **Label the parts of a diagram inside the diagram** (a shaded band with its name, a caption next to the row). Never make the audience guess from words like "top", "bottom", "left" that the picture does not show; if the text refers to a part, use the same name and colour as the label.

## 6. Images

- **Crop to the important lines.** For a long traceback, keep the last lines (the error) or the lines that matter.
- **Red rectangle around the important code or error**, drawn on top of the real screenshot:
  ```bash
  magick in.png -stroke '#FF3030' -strokewidth 2 -fill none \
    -draw "rectangle x1,y1 x2,y2" -crop WxH+X+Y +repage out.png
  ```
  The box must not cut through the text: zoom in (`-scale 200%`) and check, and move it if it does. If two lines are too close to box one without hiding the other, box only the more important one.
- **Caption under every image** (`\capt{…}`): what it is, which version, when. Example: "Re-run on 21/12 with the missing line removed again (the original crash was seen only in the AI's session)."
- **For code, the caption just names the lines**, for example "`receive_message` at `v3` (lines 197, 206–210, 213–214, 217)". Do not describe the cropping ("of one screenshot", "right side cut", "middle cut"): the line numbers in the image already show it, and the crop details go in the `evidence/` README.
- **Keep the originals.** Put every uncropped screenshot in `evidence/` with a README row: slide image → source (file or exact command).
- **Terminal output: our real terminal, never a look-alike.** Use the terminal we actually use (Hoàng: QTerminal with zsh and the normal Kali prompt). Never print a fake prompt line or use another terminal with made-up colours: it looks generated. `hoang/evidence/qshot.sh` opens a new QTerminal window, types `source .venv/bin/activate; clear` and then the command as keystrokes, and captures the window:
  ```bash
  ./qshot.sh out.png <width_px> <height_px> <workdir> "python3 test_messenger.py 2>&1 | grep -E 'Test passed|^Ran|^FAILED|^OK'"
  ```
  `clear` matters: the terminal start-up lines show a private email address. Check every capture for private data before cropping.
  To run old code: `git worktree add ../ratchet-vN vN` (WORKFLOW.md), then remove it with `git worktree remove`.
- **Source code: always Sublime Text, never the terminal** (no `cat`, `sed -n`, `git show` of code). Open the real file (an old version from its worktree; a commit's diff saved as a `.diff` file) with `hoang/evidence/sshot.sh out.png <file> <line>`, or let the owner take the screenshot.
- **Code in the editor**: a screenshot of the real file in Sublime Text, taken by the person who owns the code, then cropped and boxed.

## 7. Before / After code

```latex
\before{if name in self.conns.keys():}
\after{if name not in self.conns.keys():}
```
Put a cropped screenshot of the fixed lines under it when we have one, and the result (the experiment output) last.

## 8. Appendix (for the teacher, not presented)

In its own file (`appendix.tex`), `\input` after the closing slide, after a divider "Appendix / Evidence". The corner label says `Appendix · A1 Prompts` etc.

- **A1 prompts**: first an index table (ID, who, model, date, which slide cites it), then **one slide per prompt** cited on our slides, in time order: header line (who · tool and model · date · what for), the file path on its own line, the **prompt word for word**, a **word-for-word excerpt** of the answer (`…` marks a cut), and "What we did".
- **A2 experiments**: the real commands and outputs **as text** (the test file on every tag, our experiments, the limits check), with the date of the run and where the full output is kept.
- **A3 git log**: every commit of `main` with tags and dates (11 per slide), plus the command used. Regenerate it after the last merge.
- At merge time: add each member's A1 slides, regenerate A3, recount the prompt files.

## 9. Build and check

```bash
cd deliverables/slides            # the whole deck; or cd into a member folder for one part
pdflatex slides.tex && pdflatex slides.tex          # twice, for the page total
grep -E "Overfull \\\\vbox" slides.log               # must be empty: a slide runs off the bottom
mutool draw -r 70 -o /tmp/p%02d.png slides.pdf       # render every page and look at it
rm -f slides.{aux,log,nav,out,snm,toc}
```
- pdflatex only (lualatex is broken on Hoàng's machine): `fontenc [T1,T5]`, `inputenc utf8`, TeX Gyre Heros, `lmtt`, `pifont` for ✓/✗.
- After every change, render the changed pages and look at them; an empty overflow log is not enough (corner overlays are not checked by LaTeX).
- Log every AI prompt that changed the slides in `prompts/<member>/`, as usual.
