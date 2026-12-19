# Intro2Security — Bonus Lab: Double Ratchet Chat

Repository for the bonus lab of the Intro to Security course at HUST. Our team of three implements an end-to-end encrypted messenger based on Signal's **Double Ratchet**. It also has a government escrow feature: each message key is encrypted for a government public key. The starter code comes from Stanford CS 255 Project 2 and was committed unchanged as tag `v0`.

## Team

| Member | Task | Code | Tests |
|:--|:--|:--|:--|
| Uy | A | `generate_certificate`, `receive_certificate`, session setup | 1, 6, 11 |
| Hoài Anh | B | `kdf_ck`, `kdf_rk`, `send_message`, `receive_message`, header | 2–4, 7–10, 12–15 |
| Hoàng | C | `gov_wrap`, experiment scripts, repo setup, version tags, evidence | 5, 16 |

Presentation: Hoài Anh presents Part 1 (the problem), Uy presents Part 2 (the journey) and Hoàng presents Part 3 (the final solution).

## Repository layout

```text
src/
  messenger.py         MessengerClient: the only code file we edit
  lib.py               crypto primitives from the handout (do not edit)
  question_6_code.py   ECDSA vs RSA timing script for short-answer Q6
tests/
  test_messenger.py    handout test suite (do not edit)
docs/                  lab handout and the work-process slides template
experiments/           experiment scripts E<NN>_*.py and their outputs (appendix A2)
prompts/               AI prompt log (appendix A1)
  Planning Prompts/    team planning prompts P01, P02, ...
  Uy/  Hoai Anh/  Hoang/   each member's prompts (U.., A.., H..)
  _EXAMPLE.md          template for a prompt file
WORKFLOW.md            who does what, branches, Git commands, PR rules (Vietnamese)
DECISIONS.md           design decisions log (Vietnamese)
```

## Setup

Python 3.13 is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements.txt    # pycryptodome, timeout_decorator
```

## Running the tests

```bash
# Full suite (run from tests/)
cd tests && python3 test_messenger.py; cd ..

# A single test, from the repo root
python3 -m unittest tests.test_messenger.TestFramework.test_06_invalid_certificates_are_rejected -v
```

Tests 1–16 are required. Tests 17–18 (out-of-order messages) are extra credit. Every test has a 5-second timeout.

## Versions

Only Hoàng creates tags. You can list them with `git tag -n`.

| Tag | Content | Tests passing |
|:--|:--|:--|
| `v0` | original starter code | none |
| `v1` | certificates | 1, 6, 11 |
| `v2` | one-way messaging | 2, 3, 9 |
| `v3` | full Double Ratchet + gov | 1–16 |
| `v4` | old keys cleaned up | 1–16 |
| `v5` | bonus, only if the gate is passed | custom out-of-order test |

## How we work

- No direct commits to `main`. Every change goes through a branch (`<name>/<task>`) and a Pull Request. The reviewer must be able to explain every line, and we merge with "Create a merge commit".
- No `rebase`, `push --force` or rewritten commit dates. The real git log is appendix A3.
- Each AI prompt that produced code gets its own file in `prompts/`, using the template `prompts/_EXAMPLE.md`, and goes in the same commit as that code.
- Each design decision is one line in `DECISIONS.md`.
- Experiment scripts take the path to a `src` folder as their first argument. This lets them run on old versions through `git worktree`:

  ```bash
  git worktree add ../ratchet-v1 v1
  python3 experiments/E04_replay.py ../ratchet-v1/src 2>&1 | tee experiments/E04_output_v1.txt
  git worktree remove ../ratchet-v1
  ```

`WORKFLOW.md` has the full details.
