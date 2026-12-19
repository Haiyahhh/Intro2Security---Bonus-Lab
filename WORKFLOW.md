# WORKFLOW — Double Ratchet lab

File này viết theo **tình huống**: gặp chuyện gì thì mở đúng mục đó và làm lần lượt từng bước. Kế hoạch chung (timeline, experiments, slides) nằm trong doc "Double Ratchet lab: team roadmap"; các quyết định thiết kế nằm trong `DECISIONS.md`.

## Mục lục

**Luôn nhớ:** [Ba quy tắc](#ba-quy-tắc) · [Ai làm gì](#ai-làm-gì) · [Quy ước](#quy-ước)

**Tình huống:**

| Khi nào | Mục |
|:--|:--|
| Lần đầu clone repo về máy | [T1](#t1-setup-máy-cá-nhân-một-lần) |
| Bắt đầu một việc mới | [T2](#t2-bắt-đầu-một-việc-mới) |
| Đang code, muốn lưu lại / vừa dùng AI | [T3](#t3-đang-code-commit-và-ghi-prompt) |
| `main` vừa có code mới của người khác | [T4](#t4-cập-nhật-branch-của-mình-theo-main) |
| Bị conflict khi merge | [T5](#t5-xử-lý-conflict) |
| Làm xong, muốn đưa code vào `main` | [T6](#t6-mở-pull-request) |
| **Teammate mở PR, mình là reviewer** | [T7](#t7-review-test-approve-và-merge-pr-của-teammate) |
| PR của mình bị yêu cầu sửa | [T8](#t8-pr-của-mình-bị-request-changes) |
| PR của mình vừa được merge | [T9](#t9-sau-khi-pr-được-merge) |
| Làm chung branch `ratchet` | [T10](#t10-làm-chung-branch-ratchet) |
| Vừa chốt một quyết định thiết kế | [T11](#t11-ghi-một-quyết-định) |
| Check-in 21h: tag version (chỉ Hoàng) | [T12](#t12-tag-version-chỉ-hoàng) |
| Chạy experiment | [T13](#t13-chạy-experiment) |
| Bỏ một hướng làm (dead end) | [T14](#t14-bỏ-một-hướng-làm-dead-end) |
| Thứ Hai: xuất evidence cho appendix | [T15](#t15-xuất-evidence-cho-appendix-hoàng) |
| Lỡ tay làm sai | [T16](#t16-lỡ-tay-làm-sai) |

---

## Ba quy tắc

1. **Không commit thẳng vào `main`.** Mọi thay đổi code đi qua branch và Pull Request (PR). Reviewer phải tự giải thích được từng dòng thì mới approve.
2. **Không sửa lịch sử Git.** Không `rebase`, không `push --force`, không đổi ngày commit, không squash. Appendix A3 dùng git log thật, và ngày trong đó phải khớp với prompt trong A1.
3. **Prompt đi cùng code.** Nếu một prompt sinh ra code thì file prompt đó phải nằm trong cùng commit với code.

## Ai làm gì

| Người | Task | Branch | Viết code | Test | Review PR của | Thuyết trình |
|:--|:--|:--|:--|:--|:--|:--|
| Uy | A | `uy/certificates`, `uy/session` | `generate_certificate`, `receive_certificate`, khởi tạo session cho người gửi và người nhận đầu tiên | 1, 6, 11 | Hoài Anh | Part 2 (journey) |
| Hoài Anh | B | `ha/kdf-chain`, rồi `ratchet` | `kdf_ck`, `kdf_rk`, `send_message`, `receive_message`, header | 2–4, 7–10, 12–15 | Uy | Part 1 (bài toán) |
| Hoàng | C | `hoang/gov`, `hoang/experiments` | `gov_wrap` rồi nối vào `send_message`; experiment scripts | 5, 16 | Phần gov; PR của Uy và Hoài Anh khi người review chính bận | Part 3 (giải pháp cuối) |

Câu hỏi ngắn: Uy làm Q2, Q4, Q6; Hoài Anh làm Q1, Q3; Hoàng làm Q5. Ngoài ra Hoàng lo **tag version**, evidence và appendix.

- Về code, chỉ được sửa `src/messenger.py`. Không sửa `src/lib.py` và `tests/`.
- Cả ba người cùng sửa `messenger.py`, nên **mỗi người chỉ sửa function của mình**.
- Code của Hoài Anh dùng state mà phần khởi tạo session của Uy tạo ra. Các field của state đã ghi trong `DECISIONS.md`. Trong lúc chờ, Hoài Anh viết placeholder theo đúng các field đó.
- Task A nhỏ hơn Task B nhiều. Làm xong certificates và session thì Uy chuyển sang review và pair với Hoài Anh trên branch `ratchet` (xem [T10](#t10-làm-chung-branch-ratchet)).

---

## T1. Setup máy cá nhân (một lần)

Repo đã được tạo (private), tag `v0` là starter code gốc. Mỗi người chỉ cần làm như sau:

```bash
git clone git@github.com:Haiyahhh/Intro2Security---Bonus-Lab.git
cd Intro2Security---Bonus-Lab

# Dùng tên thật, vì A3 hiển thị tên này
git config user.name "Họ Tên Thật"
git config user.email "email@example.com"

# Môi trường Python (khuyên dùng Python 3.13)
python3 -m venv .venv
source .venv/bin/activate          # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements.txt

# Kiểm tra: lúc đầu tất cả test fail vì chưa có code, như vậy là bình thường
cd tests && python3 test_messenger.py; cd ..
```

Nên cài thêm **GitHub CLI** (`gh`) để review PR từ terminal, rồi đăng nhập một lần bằng `gh auth login`. Trên Windows nên dùng **Git Bash** để mọi lệnh trong file này chạy y như trên Linux/macOS.

Mỗi lần mở terminal mới để làm việc, nhớ chạy lại `source .venv/bin/activate`.

---

## T2. Bắt đầu một việc mới

```bash
git switch main
git pull                               # lấy main mới nhất
git switch -c uy/certificates          # tạo branch mới: <tên>/<việc>
```

Branch đã có từ trước (của mình hoặc người khác đã push):

```bash
git fetch origin
git switch uy/certificates             # Git tự nối với origin/uy/certificates
git pull
```

---

## T3. Đang code: commit và ghi prompt

1. **Vừa dùng AI?** Tạo file prompt **ngay lúc đó**, trước khi quên (xem [Quy ước → File prompt](#file-prompt)).
2. Chạy test:

   ```bash
   cd tests && python3 test_messenger.py; cd ..
   ```

3. Kiểm tra mình sắp commit những gì. Chỉ nên thấy `src/messenger.py` và file prompt:

   ```bash
   git status
   git diff
   ```

4. Commit code cùng với file prompt sinh ra nó:

   ```bash
   git add src/messenger.py prompts/Uy/U03.md
   git commit -m "receive_certificate: verify CA signature [U03]"
   ```

5. Đẩy lên GitHub:

   ```bash
   git push -u origin uy/certificates     # lần đầu
   git push                               # các lần sau
   ```

Nên commit nhỏ và thường xuyên. Mỗi commit là một bước của journey trong slides.

---

## T4. Cập nhật branch của mình theo `main`

Làm việc này khi `main` vừa merge PR của người khác, và **bắt buộc làm trước khi mở PR**:

```bash
git status                     # phải sạch; nếu còn thay đổi thì commit trước (T3)
git fetch origin
git merge origin/main
```

- Không có conflict: chạy lại test, rồi `git push`.
- Có conflict: làm theo [T5](#t5-xử-lý-conflict).

---

## T5. Xử lý conflict

1. `git status` sẽ liệt kê file bị conflict (thường là `src/messenger.py`).
2. Mở file đó và tìm các khối:

   ```text
   <<<<<<< HEAD
   (code của mình)
   =======
   (code từ main)
   >>>>>>> origin/main
   ```

3. Giữ đúng phần của **cả hai** người: function của mình lấy bản của mình, function của người khác lấy bản từ `main`. Xoá ba dòng đánh dấu `<<<<<<<`, `=======`, `>>>>>>>`.
4. Chạy test để chắc chắn không làm hỏng gì.
5. Kết thúc merge:

   ```bash
   git add src/messenger.py
   git commit                     # giữ nguyên message mặc định "Merge ..."
   git push
   ```

Không chắc nên giữ phần nào thì **dừng lại và hỏi người viết đoạn code đó**. Muốn huỷ để làm lại từ đầu: `git merge --abort`.

---

## T6. Mở Pull Request

1. Cập nhật branch theo `main` ([T4](#t4-cập-nhật-branch-của-mình-theo-main)) và push.
2. Tự review trước: `git diff origin/main...HEAD` (ba dấu chấm nghĩa là chỉ xem phần mình thay đổi).
3. Mở PR vào `main`:
   - **Trên GitHub:** vào repo, bấm "Compare & pull request" (hoặc tab *Pull requests* → *New pull request*), chọn `base: main`, `compare: <branch của mình>`.
   - **Bằng `gh`:** `gh pr create --base main`
4. Phần mô tả PR ghi đủ ba ý:

   ```text
   Làm gì: receive_certificate kiểm tra chữ ký CA, raise "Tampering detected!"
   Test pass: 1, 6, 11 (output dán bên dưới)
   Prompt: U02, U03
   ```

5. Gán reviewer theo bảng [Ai làm gì](#ai-làm-gì), rồi nhắn cho reviewer biết.

Sau khi PR đã mở, mỗi lần `git push` lên branch đó, PR tự cập nhật. Không cần mở PR mới.

---

## T7. Review, test, approve và merge PR của teammate

Đây là việc của **reviewer**. Làm đủ các bước theo thứ tự. Chỉ được approve khi bước 2 và bước 3 đều đạt.

### Bước 0. Chuẩn bị

Commit hoặc cất code đang làm dở, để không lẫn với code của PR:

```bash
git status
# nếu còn thay đổi chưa commit:
git stash                      # cất tạm; lấy lại sau bằng: git stash pop
```

Xem danh sách PR đang mở và số của PR cần review (ví dụ `#3`):

```bash
gh pr list
```

(Hoặc xem tab *Pull requests* trên GitHub.)

### Bước 1. Lấy code của PR về máy

```bash
gh pr checkout 3               # tạo/chuyển sang branch của PR #3
```

Nếu không dùng `gh`:

```bash
git fetch origin
git switch uy/certificates     # tên branch ghi trên trang PR
git pull
```

Kiểm tra lại đang đứng đúng branch: `git status`.

### Bước 2. Test

1. Chạy toàn bộ test trên branch của PR:

   ```bash
   cd tests && python3 test_messenger.py 2>&1 | tee /tmp/pr_tests.txt; cd ..
   grep -E "Test passed|tests passed|Some tests failed" /tmp/pr_tests.txt
   ```

2. So với `main` để biết PR có làm hỏng test nào đang pass không:

   ```bash
   git switch main && git pull
   cd tests && python3 test_messenger.py 2>&1 | grep -E "Test passed|tests passed|Some tests failed"; cd ..
   git switch -                   # quay lại branch của PR
   ```

3. Đạt khi thoả cả hai điều kiện:
   - Các test mà mô tả PR nói là pass thì đúng là pass.
   - Không có test nào đang pass trên `main` mà lại fail trên PR.

   Test thuộc phần của người khác mà chưa ai viết thì fail là bình thường.

4. Một test cụ thể bị fail thì chạy riêng nó để xem lỗi:

   ```bash
   python3 -m unittest tests.test_messenger.TestFramework.test_06_invalid_certificates_are_rejected -v
   ```

### Bước 3. Đọc code

Xem PR thay đổi những file nào, rồi đọc từng dòng:

```bash
git diff --stat origin/main...HEAD     # danh sách file thay đổi
git diff origin/main...HEAD            # nội dung thay đổi
git log --oneline origin/main..HEAD    # các commit trong PR
```

(Hoặc tab *Files changed* trên trang PR.)

Checklist:

- [ ] Code chỉ sửa trong `src/messenger.py`, và chỉ sửa function của người mở PR. Không đụng `src/lib.py` và `tests/`.
- [ ] Mình tự giải thích được **từng dòng**: dòng đó làm gì, và tại sao cần nó.
- [ ] Code khớp với `DECISIONS.md` (tên field của state, tên field trong header, thứ tự argument của `hkdf`, ...).
- [ ] Commit nào có code do AI viết thì có file prompt nằm trong cùng commit, và file đó điền đủ các mục.
- [ ] Commit message đúng format: `<function hoặc việc>: <làm gì> [<prompt ID>]`.
- [ ] Không có file rác: `__pycache__/`, `.venv/`, file tạm.

### Bước 4. Hỏi hoặc yêu cầu sửa

Chỗ nào không hiểu thì **comment hỏi ngay trên PR**. Những câu hỏi này cũng là cách luyện cho oral defense.

- **Trên GitHub:** tab *Files changed*, bấm dấu `+` cạnh dòng cần hỏi để comment. Xong thì bấm *Review changes* → *Request changes* (nếu cần sửa) hoặc *Comment* (nếu chỉ hỏi).
- **Bằng `gh`:**

  ```bash
  gh pr review 3 --comment -b "Dòng 120: tại sao dùng CKr thay vì CKs?"
  gh pr review 3 --request-changes -b "Test 6 fail: message lỗi phải đúng 'Tampering detected!'"
  ```

Sau đó chờ người mở PR sửa ([T8](#t8-pr-của-mình-bị-request-changes)). Khi họ báo đã sửa xong, lấy code mới về rồi **làm lại từ Bước 2**:

```bash
gh pr checkout 3     # hoặc: git switch <branch> && git pull
```

### Bước 5. Approve

Chỉ approve khi Bước 2 đạt, checklist ở Bước 3 đã tick hết và các câu hỏi đã được trả lời.

- **Trên GitHub:** *Files changed* → *Review changes* → *Approve*.
- **Bằng `gh`:** `gh pr review 3 --approve -b "Test 1, 6, 11 pass; đã đọc hết."`

GitHub không cho tự approve PR của chính mình, nên PR nào cũng cần một người khác approve.

### Bước 6. Merge

1. Trên trang PR, nếu GitHub báo *This branch has conflicts* hoặc *out-of-date with the base branch*: nhờ người mở PR làm [T4](#t4-cập-nhật-branch-của-mình-theo-main), rồi quay lại Bước 2.
2. Merge bằng **merge commit**, không dùng "Squash" hay "Rebase":
   - **Trên GitHub:** mở mũi tên cạnh nút merge, chọn **"Create a merge commit"**, rồi bấm *Confirm merge*.
   - **Bằng `gh`:** `gh pr merge 3 --merge`
3. **Không xoá branch** sau khi merge. Tên branch xuất hiện trong git log của A3.

### Bước 7. Sau khi merge

```bash
git switch main
git pull
cd tests && python3 test_messenger.py; cd ..     # test lại trên main
git stash pop                                    # chỉ chạy nếu ở Bước 0 có stash
```

Nhắn cho cả nhóm: "PR #3 đã merge vào main, mọi người `git pull` / merge `origin/main` nhé". Nếu PR này hoàn thành một version (`v1`, `v2`, ...) thì báo cho Hoàng để tag ([T12](#t12-tag-version-chỉ-hoàng)).

---

## T8. PR của mình bị request changes

1. Đọc hết comment trên PR. Câu nào chỉ là câu hỏi thì trả lời ngay trong comment.
2. Sửa code trên **chính branch đó** (không mở PR mới):

   ```bash
   git switch uy/certificates
   git pull
   # sửa code, chạy test (T3)
   git add src/messenger.py
   git commit -m "receive_certificate: fix error message per review"
   git push
   ```

3. Bấm *Resolve conversation* ở các comment đã xử lý, rồi nhắn reviewer review lại.

Lần sửa này có dùng AI thì vẫn tạo file prompt như bình thường. Nếu AI trả lời sai thì giữ lại file đó, vì cần cho slide "AI was wrong".

---

## T9. Sau khi PR được merge

```bash
git switch main
git pull
```

Có thể xoá branch ở máy mình (branch trên GitHub vẫn giữ):

```bash
git branch -d uy/certificates
```

Việc tiếp theo bắt đầu lại từ [T2](#t2-bắt-đầu-một-việc-mới).

---

## T10. Làm chung branch `ratchet`

Hoài Anh viết code, Uy pair và review.

```bash
# Một người tạo branch:
git switch main && git pull
git switch -c ratchet
git push -u origin ratchet

# Người kia lấy về:
git fetch origin
git switch ratchet
```

Quy tắc khi hai người cùng push lên một branch:

- **Luôn `git pull` trước khi bắt đầu code và trước khi push.**
- `git push` bị từ chối thì chạy `git pull`, sửa conflict nếu có ([T5](#t5-xử-lý-conflict)), rồi push lại. Không dùng `--force`.

Nối phần session của Uy vào: merge PR session của Uy vào `main` trước, rồi trên branch `ratchet` chạy `git merge origin/main` để thay placeholder bằng code thật. Nên ngồi cùng nhau (hoặc share màn hình) lúc nối hai phần này.

Khi `ratchet` xong, mở PR vào `main` ([T6](#t6-mở-pull-request)). Uy đã pair rồi nên Hoàng là người review ([T7](#t7-review-test-approve-và-merge-pr-của-teammate)).

---

## T11. Ghi một quyết định

Ghi một dòng vào `DECISIONS.md` ngay khi quyết định, rồi commit trên branch đang làm (hoặc một branch riêng nếu không gắn với code nào):

```text
2026-12-19 | Uy, Hoài Anh | hkdf(dh_out, rk, "ratchet") -- rk làm salt, theo spec KDF_RK | Signal spec 5.2
```

Format: `ngày | ai quyết định | quyết định | lý do hoặc nguồn`. Quyết định nào ảnh hưởng tới code của người khác (tên field, kiểu dữ liệu) thì nhắn cho cả nhóm.

---

## T12. Tag version (chỉ Hoàng)


Nối phần session của Uy vào: merge PR session của Uy vào `main` trước, rồi trên branch `ratchet` chạy `git merge origin/main` để thay placeholder bằng code thật. Nên ngồi cùng nhau (hoặc share màn hình) lúc nối hai phần này.

Khi `ratchet` xong, mở PR vào `main` ([T6](#t6-mở-pull-request)). Uy đã pair rồi nên Hoàng là người review ([T7](#t7-review-test-approve-và-merge-pr-của-teammate)).

---

## T11. Ghi một quyết định

Ghi một dòng vào `DECISIONS.md` ngay khi quyết định, rồi commit trên branch đang làm (hoặc một branch riêng nếu không gắn với code nào):

```text
2026-12-19 | Uy, Hoài Anh | hkdf(dh_out, rk, "ratchet") -- rk làm salt, theo spec KDF_RK | Signal spec 5.2
```

Format: `ngày | ai quyết định | quyết định | lý do hoặc nguồn`. Quyết định nào ảnh hưởng tới code của người khác (tên field, kiểu dữ liệu) thì nhắn cho cả nhóm.

---

## T12. Tag version (chỉ Hoàng)

Làm ở mỗi buổi check-in 21h, khi một version đã merge vào `main` và pass đúng các test của nó. Chỉ Hoàng tag để tag không bị trùng hay lệch.

```bash
git switch main && git pull
cd tests && python3 test_messenger.py; cd ..          # xác nhận đúng test cần pass
git tag -a v1 -m "v1: certificates (tests 1, 6, 11 pass)"
git push origin v1
```

Lưu output test của version đó (E01). Nhánh `main` không nhận commit trực tiếp, nên làm trên branch riêng rồi mở PR:

```bash
git switch -c hoang/e01-v1
cd tests && python3 test_messenger.py 2>&1 | tee ../experiments/E01_tests_v1.txt; cd ..
git add experiments/E01_tests_v1.txt
git commit -m "E01: test output at v1"
git push -u origin hoang/e01-v1
gh pr create --base main
```

| Tag | Khi nào | Test |
|:--|:--|:--|
| `v0` | Sáng thứ Bảy (starter code gốc) | Chưa có |
| `v1` | Tối thứ Bảy | 1, 6, 11 |
| `v2` | Tối thứ Bảy | Các test một chiều (2, 3, 9) |
| `v3` | Tối Chủ nhật | 1 đến 16 |
| `v4` | Thứ Hai | 1 đến 16, đã dọn key cũ |
| `v5` | Chỉ khi qua bonus gate (12h thứ Hai, `v3` pass 1–16) | Out-of-order test tự viết |

Xem danh sách tag: `git tag -n`

---

## T13. Chạy experiment

Script đặt ở `experiments/E<NN>_<tên>.py`. Mỗi script nhận đường dẫn tới folder `src` cần test, nhờ vậy chạy được trên **bất kỳ version cũ nào**:

```python
import sys, os
src = sys.argv[1] if len(sys.argv) > 1 else "src"
sys.path.insert(0, os.path.abspath(src))
from messenger import MessengerClient
```

Chạy trên version hiện tại:

```bash
python3 experiments/E04_replay.py 2>&1 | tee experiments/E04_output_v3.txt
```

Chạy trên một version cũ bằng `git worktree`. Lệnh này mở version cũ ở folder bên cạnh mà không đụng vào folder đang làm việc:

```bash
git worktree add ../ratchet-v1 v1
python3 experiments/E04_replay.py ../ratchet-v1/src 2>&1 | tee experiments/E04_output_v1.txt
git worktree remove ../ratchet-v1
```

Ở đầu mỗi file output, ghi dòng lệnh đã chạy và tag, vì slide A2 cần cả command lẫn output. Commit cả script lẫn output trên branch `hoang/experiments`, rồi mở PR như bình thường.

---

## T14. Bỏ một hướng làm (dead end)

Vẫn tag lại branch đó trước khi bỏ để còn evidence. Ai cũng được làm, nhưng **báo cho Hoàng** để không trùng tên tag:

```bash
git tag -a v2b -m "dead end: <bỏ vì sao>" ha/kdf-chain-old
git push origin v2b
```

Không xoá branch đó. Ghi lý do bỏ vào `DECISIONS.md` ([T11](#t11-ghi-một-quyết-định)).

---

## T15. Xuất evidence cho appendix (Hoàng)

Làm vào thứ Hai.

- **A3 (git log)**, đúng format của template:

  ```bash
  git log --all --date=short --pretty=format:'%h %ad %an%d %s' > experiments/A3_git_log.txt
  ```


  ```bash
  git log --all --date=short --pretty=format:'%h %ad %an%d %s' > experiments/A3_git_log.txt
  ```

- **A1:** gom tất cả file trong `prompts/` (mọi folder) theo thứ tự ngày giờ.
- **A2:** các file `experiments/E*_output_*.txt`.

---

## T16. Lỡ tay làm sai

| Gặp | Làm |
|:--|:--|
| `git push` bị từ chối (rejected) | `git pull` (hoặc `git merge origin/main`), sửa conflict, rồi push lại. Không dùng `--force`. |
| Lỡ commit vào `main` ở máy mình, **chưa push** | `git switch -c <tên>/<việc>` để giữ commit lại trên branch mới, rồi `git switch main && git reset --hard origin/main` |
| Lỡ push lên `main` | Không force push. Báo cả nhóm. Nếu cần bỏ commit đó: `git revert <commit>` trên một branch mới, rồi mở PR. |
| Đang sửa dở mà cần chuyển branch | `git stash`, chuyển branch, xong việc thì quay lại và `git stash pop` |
| Lỡ add `__pycache__` | Kiểm tra `.gitignore`, rồi `git rm -r --cached src/__pycache__` |
| Merge bị rối, muốn huỷ | `git merge --abort` |
| Không biết đang ở branch nào | `git status` |
| Muốn xem ai sửa dòng nào | `git blame src/messenger.py` |
| Test chạy báo `ModuleNotFoundError: Crypto` | Chưa bật venv: `source .venv/bin/activate` |

---

## Quy ước

### Tên branch

`<tên>/<việc>`, ví dụ `uy/certificates`, `ha/kdf-chain`, `hoang/gov`. Riêng `ratchet` là branch chung.

### Commit message

`<function hoặc việc>: <làm gì> [<prompt ID nếu có>]`

```text
kdf_ck: derive mk and next ck with HMAC [A02]
send_message: build full header before encrypt
E05: storage size after 1000 messages
```

### File prompt

Mỗi người có folder và prefix riêng, nên số không bao giờ bị trùng:

| Ai | Folder | ID |
|:--|:--|:--|
| Uy | `prompts/Uy/` | `U01`, `U02`, ... |
| Hoài Anh | `prompts/Hoai Anh/` | `A01`, `A02`, ... |
| Hoàng | `prompts/Hoang/` | `H01`, `H02`, ... |
| Cả nhóm (chat lập kế hoạch) | `prompts/Planning Prompts/` | `P01`, `P02`, ... |

- **Mỗi file chỉ chứa một cặp prompt/answer**, kể cả khi nhiều prompt nằm trong cùng một đoạn chat.
- Cách tạo: copy `prompts/_EXAMPLE.md` vào folder của mình, đổi tên thành ID, rồi điền vào. `prompts/Planning Prompts/P01.md` là một file đã điền đầy đủ để tham khảo.
- Prompt luôn chép **nguyên văn**. Nếu không có share link thì dán toàn bộ câu trả lời và đổi tiêu đề thành "Answer (nguyên văn)".
- Prompt về công cụ (Git, cài đặt môi trường, dịch tài liệu) không cần file riêng: ghi một dòng vào `prompts/OTHER.md` (ngày, người hỏi, tool, hỏi gì). Appendix A1 có một câu nói rằng nhóm có dùng AI cho các việc này.
- Khi AI trả lời sai, **giữ lại file đó**, vì template cần ít nhất một slide "AI was wrong".

Format:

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
```
