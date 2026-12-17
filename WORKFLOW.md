# WORKFLOW — Double Ratchet lab

File này nói ai làm gì, làm trên branch nào, và chạy lệnh Git nào. Kế hoạch chung (timeline, experiments, slides) nằm trong doc "Double Ratchet lab: team roadmap".

Ba quy tắc quan trọng nhất:

1. **Không commit thẳng vào `main`.** Mọi thay đổi đi qua branch và Pull Request (PR). Reviewer phải giải thích được từng dòng thì mới merge.
2. **Không sửa lịch sử Git.** Không `push --force` lên `main`, không đổi ngày commit. Appendix A3 dùng git log thật, ngày phải khớp với prompt trong A1.
3. **Prompt đi cùng code.** Prompt nào sinh ra code thì file prompt đó nằm trong cùng commit với code.

---

## 1. Ai làm gì

| Người | Task | Branch | Viết code | Test | Review PR của | Việc khác |
|:--|:--|:--|:--|:--|:--|:--|
| Uy | A | `uy/certificates`, `uy/session` | `generate_certificate`, `receive_certificate`, khởi tạo session cho người gửi và người nhận đầu tiên | 1, 6, 11 | Hoài Anh | Q2, Q4, Q6; Part 1 slides |
| Hoài Anh | B | `ha/kdf-chain`, rồi `ratchet` | `kdf_ck`, `kdf_rk`, `send_message`, `receive_message`, header | 2–4, 7–10, 12–15 | Uy | Q1, Q3; Part 2 slides |
| Hoàng | C | `hoang/gov`, `hoang/experiments` | Viết `gov_wrap` rồi nối vào `send_message`, experiment scripts | 5, 16 | Phần gov | Setup repo, **tag version**, evidence, appendix; Q5; Part 3 slides |

- **Chỉ Hoàng tạo tag** (`v0`, `v1`, ...) để không bị trùng hay lệch tag.
- Hoài Anh viết cả send lẫn receive, nên hai phía luôn derive cùng một bộ key.
- Code của Hoài Anh phụ thuộc vào state mà phần khởi tạo session của Uy tạo ra. Chốt các field của state trong buổi họp 9h và ghi vào `DECISIONS.md`, để Hoài Anh dùng placeholder đúng như vậy trong lúc chờ.
- Task B lớn hơn Task A nhiều. Làm xong certificates và session thì Uy chuyển sang review và pair với Hoài Anh trên branch `ratchet` (xem mục 5).
- Theo handout, chỉ sửa `src/messenger.py` trong phần code. Không sửa `lib.py` hay `tests/`.

---

## 2. Setup repo (Hoàng, làm một lần trong buổi họp 9h)

Repo phải để **private** vì đây là bài tập của lớp.

```bash
# 1. Giải nén starter code, bỏ folder __MACOSX
unzip starter-code.zip -d tmp
mkdir double-ratchet
cp -r tmp/project2/. double-ratchet/
cd double-ratchet

# 2. Tạo repo và .gitignore
git init -b main
printf '__pycache__/\n*.pyc\n.venv/\n__MACOSX/\n.DS_Store\n' > .gitignore
mkdir prompts experiments
touch prompts/.gitkeep experiments/.gitkeep DECISIONS.md
cp /path/to/WORKFLOW.md .

# 3. Commit đầu tiên: starter code nguyên bản
git add .
git commit -m "Starter code from CS 255 project 2 (unchanged)"
```

`src/messenger.py` phải là bản gốc trong file zip, trong đó cả bốn method đều còn `raise NotImplementedError`. Không chép file `messenger.py` nào khác vào.

Sau đó Hoàng tag `v0` và đẩy lên GitHub (tạo repo **trống, private** trên GitHub trước, rồi add Uy và Hoài Anh làm collaborator):

```bash
git tag -a v0 -m "v0: original starter code"
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main --tags
```

---

## 3. Setup máy cá nhân (mỗi người, một lần)

```bash
git clone https://github.com/<user>/<repo>.git
cd <repo>

# Tên thật: A3 hiển thị tên này
git config user.name "Họ Tên Thật"
git config user.email "email@example.com"

# Môi trường Python (khuyên dùng Python 3.13)
python3 -m venv .venv
source .venv/bin/activate          # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements.txt

# Chạy test: lúc đầu tất cả sẽ fail, vì chưa có code
cd tests && python3 test_messenger.py && cd ..
```

Trên Windows nên dùng **Git Bash**, để các lệnh ở đây (kể cả `tee`) chạy y như trên.

---

## 4. Vòng làm việc hằng ngày (mỗi người)

**Bắt đầu một việc mới:**

```bash
git switch main
git pull
git switch -c uy/certificates          # tên branch: <tên>/<việc>
```

**Trong lúc làm:** commit nhỏ, thường xuyên. Mỗi lần dùng AI thì tạo file prompt (mục 6) **ngay lúc đó**.

```bash
cd tests && python3 test_messenger.py; cd ..
git add src/messenger.py prompts/U03.md
git commit -m "receive_certificate: verify CA signature [U03]"
git push -u origin uy/certificates     # lần đầu; các lần sau chỉ cần: git push
```

**Lấy code mới của người khác về** (làm trước khi mở PR, và mỗi khi `main` có thay đổi):

```bash
git fetch origin
git merge origin/main
# Nếu bị conflict: mở src/messenger.py, giữ đúng phần của cả hai người,
# xoá các dòng <<<<<<< ======= >>>>>>>, rồi:
git add src/messenger.py
git commit
```

Cả ba người cùng sửa một file `messenger.py`, nên **chỉ sửa function của mình** và merge `origin/main` thường xuyên để conflict nhỏ.

Không dùng `git rebase` và `git push --force`: chúng viết lại lịch sử và dễ làm mất code của người khác.

**Commit message:** `<function hoặc việc>: <làm gì> [<prompt ID nếu có>]`

```text
kdf_ck: derive mk and next ck with HMAC [A02]
send_message: build full header before encrypt
E05: storage size after 1000 messages
```

---

## 5. Pull Request và review

1. Push branch, rồi mở PR vào `main` trên GitHub. Phần mô tả PR ghi: làm gì, test nào pass, prompt ID nào.
2. Reviewer (theo bảng ở mục 1) đọc từng dòng. Chỗ nào không hiểu thì comment hỏi ngay trên PR. Các câu hỏi này cũng là cách luyện cho oral defense.
3. Chỉ bấm **Approve** khi reviewer tự giải thích được mọi dòng.
4. Merge bằng **"Create a merge commit"**. Không dùng "Squash", vì nó gộp các commit lại và làm mất các bước của journey.
5. Sau khi merge, mọi người chạy `git switch main && git pull`.

**Branch `ratchet` (Hoài Anh viết, Uy pair và review, Chủ nhật):**

```bash
# Một người tạo:
git switch main && git pull
git switch -c ratchet
git push -u origin ratchet

# Người kia lấy về:
git fetch origin
git switch ratchet

# Trước khi code và trước khi push, luôn chạy:
git pull
```

Uy merge phần khởi tạo session vào `ratchet` (hoặc vào `main` trước, rồi Hoài Anh chạy `git merge origin/main`), để Hoài Anh thay placeholder bằng code thật. Nên ngồi cùng nhau (hoặc share màn hình) trong lúc nối hai phần này.

---

## 6. Ghi lại prompt (A1)

Mỗi người có prefix riêng nên không bao giờ trùng số: **Uy = `U`**, **Hoài Anh = `A`**, **Hoàng = `H`**. File đặt là `prompts/U01.md`, `prompts/A01.md`, `prompts/H01.md`, ... Prompt chung của nhóm (chat lập kế hoạch với Claude) dùng prefix `P`: `prompts/P01.md`, `P02.md`, ... **Mỗi file chỉ chứa một cặp prompt/answer**, kể cả khi nhiều prompt nằm trong cùng một đoạn chat.

Mẫu file prompt: copy `prompts/_EXAMPLE.md`, đổi tên thành ID của mình, rồi điền vào. Xem `prompts/P01.md` để có một file đã điền đầy đủ. Format:

```markdown
# U03 — receive_certificate signature check

- Ngày giờ: 2026-12-19 10:30 (GMT+7)
- Người hỏi: Uy
- Tool: ChatGPT, model <tên model>
- Version, step: `v1`; step 1: certificates
- Share link: https://...
- File gửi kèm: `messenger.py` (chỉ thêm dòng này khi có gửi file)

## Prompt (nguyên văn)

> ...

## Answer (tóm tắt; bản đầy đủ ở share link)

...

## Mình đã làm gì với câu trả lời

Dùng nguyên / Sửa (sửa gì) / Bỏ (vì sao, ví dụ: test 6 fail, trái với spec section 3.5)
```

Không có share link: dán toàn bộ câu trả lời nguyên văn và đổi tiêu đề thành "Answer (nguyên văn)".

Prompt về công cụ (Git, cài đặt môi trường, dịch tài liệu) không cần file riêng: ghi một dòng vào `prompts/OTHER.md` (ngày, người hỏi, tool, hỏi gì). Appendix A1 có một câu nói rằng nhóm có dùng AI cho các việc này.

Khi AI trả lời sai, **giữ lại file đó**: template cần ít nhất một slide "AI was wrong".

---

## 7. Tag version (chỉ Hoàng, ở mỗi buổi check-in 21h)

Khi một version đã merge vào `main` và pass đúng các test của nó:

```bash
git switch main && git pull
git tag -a v1 -m "v1: certificates (tests 1, 6, 11 pass)"
git push origin v1
```

Sau đó lưu output test của version đó (E01):

```bash
cd tests && python3 test_messenger.py 2>&1 | tee ../experiments/E01_tests_v1.txt; cd ..
git add experiments/E01_tests_v1.txt
git commit -m "E01: test output at v1"
git push
```

| Tag | Khi nào | Test |
|:--|:--|:--|
| `v0` | Sáng thứ Bảy (starter code gốc) | Chưa có |
| `v1` | Tối thứ Bảy | 1, 6, 11 |
| `v2` | Tối thứ Bảy | Các test một chiều (2, 3, 9) |
| `v3` | Tối Chủ nhật | 1 đến 16 |
| `v4` | Thứ Hai | 1 đến 16, đã dọn key cũ |
| `v5` | Chỉ khi qua bonus gate | Out-of-order test tự viết |

**Dead end** (hướng làm bị bỏ): vẫn tag lại trước khi bỏ branch, để còn evidence:

```bash
git tag -a v2b -m "dead end: <bỏ vì sao>" ha/kdf-chain-old
git push origin v2b
```

Xem danh sách tag: `git tag -n`

---

## 8. Experiments (A2)

Script nằm ở `experiments/E02_tamper_header.py`, `E05_storage.py`, ... Mỗi script nhận đường dẫn tới folder `src` cần test, để chạy được trên **bất kỳ version cũ nào**:

```python
import sys, os
src = sys.argv[1] if len(sys.argv) > 1 else "src"
sys.path.insert(0, os.path.abspath(src))
from messenger import MessengerClient
```

Chạy một experiment trên một version cũ bằng `git worktree`. Lệnh này mở version cũ ở folder bên cạnh mà không đụng vào folder đang làm việc:

```bash
git worktree add ../ratchet-v1 v1
python3 experiments/E04_replay.py ../ratchet-v1/src 2>&1 | tee experiments/E04_output_v1.txt
git worktree remove ../ratchet-v1
```

Trên version hiện tại thì chỉ cần:

```bash
python3 experiments/E04_replay.py 2>&1 | tee experiments/E04_output_v3.txt
```

Ở đầu mỗi file output, ghi dòng lệnh đã chạy và tag (slide A2 cần cả command lẫn output). Sau đó commit cả script và output.

---

## 9. DECISIONS.md

Mỗi quyết định thiết kế là một dòng, commit ngay khi quyết định:

```text
2026-12-19 | Uy, Hoài Anh | hkdf(dh_out, rk, "ratchet") -- rk làm salt, theo spec KDF_RK | Signal spec 5.2
```

---

## 10. Xuất evidence cho appendix (Hoàng, thứ Hai)

A3, git log theo đúng format của template:

```bash
git log --all --date=short --pretty=format:'%h %ad %an%d %s' > experiments/A3_git_log.txt
```

A1: gom tất cả file trong `prompts/` theo thứ tự ngày giờ. A2: các file `experiments/E*_output_*.txt`.

---

## 11. Lỗi thường gặp

| Gặp | Làm |
|:--|:--|
| `git push` bị từ chối (rejected) | `git pull` (hoặc `git merge origin/main`), sửa conflict, rồi push lại. Không dùng `--force`. |
| Lỡ commit vào `main` ở máy mình, chưa push | `git switch -c <tên>/<việc>` để giữ commit, rồi `git switch main && git reset --hard origin/main` |
| Lỡ add `__pycache__` | Kiểm tra `.gitignore`, rồi `git rm -r --cached src/__pycache__` |
| Không biết đang ở branch nào | `git status` |
| Muốn xem ai sửa dòng nào | `git blame src/messenger.py` |
