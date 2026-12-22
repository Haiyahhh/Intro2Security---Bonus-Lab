# DECISIONS

Mỗi dòng là một quyết định: `ngày | ai quyết định | quyết định | lý do hoặc nguồn`.
Chỗ `<...>` là phần cần điền từ buổi họp trước khi commit.
Quyết định cũ không sửa hay xoá; quyết định mới thay thế thì ghi thêm một dòng và nói rõ thay dòng nào. Mục "Chênh lệch giữa kế hoạch và repo" ở cuối file đối chiếu roadmap (`docs/Double Ratchet lab team roadmap.md`), `WORKFLOW.md` và các tag thật.

## 2026-12-19 (thứ Bảy)

2026-12-19 | Cả nhóm | Chia việc theo Task A/B/C: Uy viết certificates và khởi tạo session (test 1, 6, 11; Q2, Q4, Q6); Hoài Anh viết `kdf_ck`, `kdf_rk`, `send_message`, `receive_message` (test 2–4, 7–10, 12–15; Q1, Q3); Hoàng viết `gov_wrap`, experiments, evidence (test 5, 16; Q5) | Một người viết cả send lẫn receive thì hai phía luôn derive cùng một bộ key; Uy review và pair với Hoài Anh sau khi xong Task A. Nguồn: P06

2026-12-19 | Hoàng | Viết lại `gov_wrap` từ đầu; tag `v0` là starter code gốc| `gov_wrap` viết ban đầu thuần sử dụng AI mà không có phần kiểm chứng do cần làm lại từ đầu để có thể theo dõi tiến độ và ghi chép prompts. Nguồn: P08

2026-12-19 | Cả nhóm | State của mỗi contact trong `self.conns[name]` gồm: DHs, DHr, RK, CKs, CKr | Tên field theo Signal spec section 3.2; bỏ Ns, Nr, PN vì chưa làm bonus. Nguồn: P09

2026-12-19 | Cả nhóm | Giá trị ban đầu sau khi khởi tạo session: người gửi đầu tiên: `rk0 = compute_dh(cert private của mình, cert public của người nhận)`, tạo ratchet key pair mới `DHs`, `DHr` = cert public key của người nhận, một bước root KDF cho ra `RK`, `CKs`, `CKr = None`; người nhận đầu tiên: `rk0` tính từ phía mình, `DHs` = cert key pair của mình (`self._identity`), `DHr = None`, `CKs = CKr = None` (điền ngày 2026-12-20 theo code của Uy) | Handout phần "Starting a session"; Signal spec section 3.3

2026-12-19 | Cả nhóm | Kiểu dữ liệu: key là `bytes`; key pair là dict `{"public", "private"}` từ `generate_eg()` | Để placeholder của Hoài Anh khớp với code của Uy

2026-12-19 | Cả nhóm | Tên field trong header cho ratchet public key: `"public_key"` (điền ngày 2026-12-20 theo code của Hoàng) | Phía send và receive phải dùng cùng một tên

2026-12-19 | Cả nhóm | Prompt ID theo người: Uy = `U01`, Hoài Anh = `A01`, Hoàng = `H01`; prompt chung của nhóm (chat lập kế hoạch với Claude) = `P01`, `P02`, ...; mỗi cặp prompt/answer một file | Tránh trùng số khi merge branch. Nguồn: P11, P13

2026-12-19 | Cả nhóm | Mọi thay đổi đi qua Pull Request; reviewer phải giải thích được từng dòng mới approve | Oral defense chiếm 50%, ai cũng phải giải thích được code của teammate

2026-12-19 | Cả nhóm | Merge bằng "Create a merge commit", không squash; không `rebase`, không `push --force` | Giữ đủ các bước và ngày thật trong git log cho appendix A3

2026-12-19 | Cả nhóm | Chỉ Hoàng tạo tag version, ở các buổi check-in 21h | Tránh tag bị trùng hoặc lệch

2026-12-19 | Cả nhóm | Experiment chạy trên version cũ bằng `git worktree`; mỗi script nhận đường dẫn tới folder `src` | Chạy script mới trên code cũ mà không đụng folder đang làm việc

2026-12-19 | Cả nhóm | Bonus (out-of-order) chỉ làm sau gate 12h thứ Hai, nếu `v3` đã freeze và pass hết test 1–16 | Phần bắt buộc ưu tiên trước

2026-12-19 | Cả nhóm | Check-in ngắn lúc 21h thứ Bảy, Chủ nhật, thứ Hai | Kiểm tra tiến độ và các gate

2026-12-19 | Cả nhóm | Người thuyết trình: Hoài Anh Part 1 (bài toán), Uy Part 2 (journey), Hoàng Part 3 (giải pháp cuối) | Phần công việc của Hoài Anh vốn đã khá nặng, đồng thời việc cả nhóm chưa hoàn thành Lab 10 vào thời điểm họp nên cần đổi lại vai trò cho phù hợp hơn. 

2026-12-19 | Cả nhóm | Bonus: nếu còn thời gian thì sẽ làm | thời gian làm khá gấp, các thành viên trong nhóm còn nhiều việc khác cần tham gia. 

2026-12-19 | Uy | Certificate dict dùng 2 field `"username"` và `"public_key"` (bytes, dạng DER); cặp khóa định danh lưu ở `self._identity` | Task A / `uy/certificates`

2026-12-19 | Uy | `self.conns[name]` dùng các key `"DHs"`, `"DHr"`, `"rk"`, `"CKs"`, `"CKr"`; receiver ban đầu dùng `self._identity` làm `"DHs"` và `"DHr": None` | Signal spec 3.3 / `uy/session`

2026-12-19 | Uy | `hkdf(dh_out, rk, "ratchet")` -- `rk` làm salt, `info_str = "ratchet"` (cần khớp với `kdf_rk` của Hoài Anh) | Signal spec 5.2 / `uy/session`

## 2026-12-20 (Chủ Nhật)

2026-12-20 | Hoài Anh | `kdf_ck(ck)` kiểm tra Chain Key đầu vào phải khác None và có độ dài 32 bytes; dùng `hmac_to_aes_key(ck, "1")` để sinh message key và `hmac_to_hmac_key(ck, "2")` để sinh chain key tiếp theo; hàm trả về `(next_ck, mk)` | Triển khai Task B theo cách tách biệt hai mục đích dẫn xuất key; thứ tự trả về khớp với cách sử dụng trong Double Ratchet. Cần xác nhận hai chuỗi "1" và "2" với đặc tả/handout trước khi chốt nếu nhóm chưa thống nhất.

2026-12-20 | Hoài Anh | `kdf_rk(rk, dh_output)` gọi `hkdf(dh_output, rk, "ratchet")` và trả về `(new_rk, chain_key)` | Giữ thống nhất với cách khởi tạo sender session của Task A: DH output là đầu vào HKDF, root key hiện tại được dùng làm `salt`, `info_str` là "ratchet". Nguồn: `code uy/session` và triển khai Task B.

2026-12-20 | Hoàng, Hoài Anh | Quyết định để  Hoàng handle phần sending và receiving thay cho Hoài Anh | Hoài Anh không tự tin với khả năng code của mình trong khi thời gian còn khá ngắn và gấp rút.

2026-12-20 | Hoàng | Đổi key root key trong `self.conns[name]` từ `"rk"` thành `"RK"` (trong `_init_sender_session`, `_init_receiver_session`, `receive_message`); thay dòng `"rk"` của Uy ngày 2026-12-19 | Khớp quyết định state ngày 2026-12-19 (DHs, DHr, RK, CKs, CKr). Nguồn: H17, H26

2026-12-20 | Hoàng | `gov_wrap`: mỗi message một cặp El Gamal mới `(r, g^r)`; mã hoá nguyên `mk` 32 bytes, không `.hex()`; trả về `(v_gov, c_gov, iv_gov)` | `gov_decrypt` trong test dùng `decode_bytes=False` rồi dùng kết quả trực tiếp làm AES key; bản `.hex()` trong PR #5 (tag `v2.1`) làm government nhận key 64 bytes. Sửa trên `hoang/sending-receiving`. Nguồn: H12, H23, H24, experiment E04

2026-12-20 | Hoàng | `receiver_iv` và `iv_gov` dùng `gen_random_salt()` mặc định 16 bytes, gọi riêng cho từng IV | Handout chỉ yêu cầu IV ngẫu nhiên mới cho mỗi lần mã hoá AES-GCM. Nguồn: H15

2026-12-20 | Hoàng | `receive_message` chỉ DH ratchet khi key trong header khác `DHr`; sau ratchet lưu `DHr` và `RK` mới | Signal spec 3.5; bản đầu so với `DHs` của chính mình nên ratchet ở mọi message, làm test 4, 9, 10, 15 fail ("MAC check failed"). Nguồn: H25, experiment E05

2026-12-20 | Hoàng | `receive_message` sửa state trước khi decrypt và không rollback khi decrypt fail (chưa dùng `copy.deepcopy`) | Test 1–18 vẫn pass; rollback để lại cho `v4` (dọn dẹp). Nguồn: H10, H18

2026-12-20 | Hoàng | Tag `v2.1` cho merge commit của PR #5 (`gov_wrap` đứng riêng, chưa được `send_message` gọi; pass test 1, 6, 11) | Roadmap không có tag riêng cho `gov_wrap`; PR #5 merge sau `v2` và trước khi phần send/receive xong, nên đặt giữa `v2` và `v3`

2026-12-20 | Hoàng | Tag `v3` đặt trên commit cuối của branch `hoang/sending-receiving` (send, receive, DH ratchet, government copy; pass test 1–18) ngay khi mở PR, không chờ merge vào `main` | Khác `WORKFLOW.md` T12 (tag sau khi merge). Commit được tag vẫn nằm trong lịch sử `main` sau khi PR merge bằng merge commit, nên checkout `v3` vẫn ra đúng code

2026-12-20 | Hoàng | Experiment để kiểm tra lúc phát triển (E02–E05) mỗi cái một folder `experiments/E<NN>_<tên>/` gồm script và ảnh chụp `test<k>_src.png` / `test<k>_res.png`; các experiment bảo mật trong roadmap (E02–E10 cũ) đánh số tiếp từ E06 | Giáo viên yêu cầu code/lệnh kiểm tra ngoài bộ test gốc kèm ảnh chụp kết quả; giữ ID không trùng. Nguồn: H20, H21

2026-12-20 | Hoàng | Đính chính dòng `gov_wrap` ngày 2026-12-20 ở trên: lỗi `.hex()` **không** nằm trong PR #5 (tag `v2.1`). Bản trong PR #5 mã hoá đúng `message_key` (bytes); `.hex()` chỉ có trong working copy chưa commit khi nối `gov_wrap` vào `send_message` trên `hoang/sending-receiving`, và đã được sửa trước commit `22f99d1` | Kiểm tra bằng `git show v2.1:src/messenger.py` (dòng `c_gov = encrypt_with_gcm(key = shared_key, plaintext = message_key, iv = iv_gov)`); dòng cũ do AI soạn nhầm. Nguồn: H23, H29

2026-12-20 | Hoàng | Phần mở đầu (title, ai làm gì, dàn ý 3 phần; slide 0.1–0.3, 0:45) do Hoàng nói thay Hoài Anh; Hoài Anh giữ Part 1 (bài toán, slide 1.1–1.3, 2:30), Uy Part 2 (7:00), Hoàng Part 3 + kết (4:00); tổng 14:15. Bổ sung dòng "Người thuyết trình" ngày 2026-12-19 | Hoàng là nhóm trưởng nên mở đầu bài thuyết trình. Nguồn: H32

2026-12-20 | Hoàng | Script thuyết trình viết theo từng slide, mỗi người tự viết phần mình trên khung chung trong `presentation/script/` (`README.md` + một file mỗi phần: người nói, thời gian, số từ tối đa, nội dung bắt buộc, evidence); slides chỉ được generate ở bước cuối bởi Hoàng (cùng Claude) từ các file script | Giữ format và style slide thống nhất giữa ba phần; roadmap chỉ ghi "slides bản nháp" ngày thứ Hai mà không nói ai làm và làm theo cách nào. Nguồn: H31

2026-12-20 | Hoàng | Tag `v2.2` (đặt sau) cho commit `fc6bee5` trên `hoang/sending-receiving`: `send_message`, `receive_message`, `gov_wrap` đã nối vào; `receive_message` còn so header key với `DHs` nên ratchet ở mọi message; pass 12/18 (fail 4, 9, 10, 15, 17, 18) | Experiment E04, E05 chạy trên commit này và nó là bước giữa step 4 (lỗi `.hex()`) và step 5 (sửa `DHr`); trên slide dùng tên tag dễ hiểu hơn mã hash. Nguồn: H33

2026-12-20 | Hoàng | Không làm bonus (skipped message keys). Trên slide và trong script nói rõ: test 17, 18 vẫn pass ở `v3` vì hai test này không bao giờ giao một message trước message cũ hơn của cùng chain (test 17 nhận 1, 2, 3 đúng thứ tự; test 18 message 2 vẫn là key kế tiếp trên receiving chain cũ của Bob sau DH ratchet); trường hợp out-of-order thật (message 2 trước message 1) fail ở `v3` | Giữ đúng sự thật khi chạy test, đồng thời giải thích được trong oral defense. Nguồn: H33, `presentation/slides/evidence/limits_check_output_v3.txt`, bảng mục 11 bên dưới

2026-12-20 | Hoàng | Chia lại người nói để chỉ đổi người 3 lần (Hoàng → Hoài Anh → Uy → Hoàng): Hoàng mở đầu (0.1–0.3, 0:45); Hoài Anh Part 1 (1.1–1.3) và đầu Part 2 (2.1 How we worked, 2.2 Version map), 3:40; Uy Part 2 từ 2.3 First version đến 2.10 Experiments (các step 1–5, AI sai), 4:50; Hoàng 2.11 How our prompts changed và Part 3, 4:35; tổng 13:50. Thay dòng chia thời gian ngày 2026-12-20 ở trên (Hoài Anh 2:30, Uy 7:00) | Phần của Uy quá nặng (11 slide, 7:00); chia theo người viết code sẽ phải đổi người 4–6 lần và Hoàng nói tới 6:50–8:45, nên ưu tiên ít lần đổi người trên sân khấu. Nguồn: H34

2026-12-20 | Hoàng | Hoàng nói từ slide 2.9 (When the AI was wrong) trở đi: 2.9, 2.10 Experiments, 2.11 và Part 3 (5:55); Uy nói 2.3–2.8 (first version và step 1–5, 3:50). Vẫn đổi người 3 lần; tổng 13:50. Thay phần chia của Uy và Hoàng trong dòng chia người nói ngay trên | Giảm thêm phần của Uy; các dòng trong slide AI sai là prompt của Hoàng (H20, H21, P13) và bảng experiment dẫn sang phần limits mà Hoàng nói. Nguồn: H35

2026-12-21 | Hoàng | Bỏ slide riêng "When the AI was wrong" (2.9): mỗi lỗi của AI (và của nhóm) được kể ngay trong bước của hành trình nơi nó xảy ra, kèm cách vượt qua và hai ảnh thật cạnh nhau, lỗi (trái) và kết quả (phải), từ `experiments/E0x_*/test*_res.png` hoặc `E01_tests_*.txt`. Step 4 tách thành 4a (E02, H20–H22) và 4b (E04, H23–H24). Hoàng nói step 4a, 4b, 5 (code của Hoàng), 2.10 rút gọn thành recap 0:25, 2.11 và Part 3 (7:15); Uy nói 2.3–2.6 (2:40); vẫn 3 lần đổi người, tổng 14:20. Lỗi thứ tự bước copy state trong kế hoạch của AI (H18) chuyển vào slide 3.4 Limits. Thay dòng 2026-12-20 "Hoàng nói từ slide 2.9" | Hoàng muốn lỗi khi code thay vì lỗi tổ chức, và lỗi gắn với hành trình có ảnh thay vì một bảng riêng (H38, H39)

2026-12-21 | Hoàng | Bỏ slide 3.3 "Why each part is there: remove it, and what breaks?" (0:55). Part 3 còn 3.1, 3.2, 3.4, 3.5 (3:05); Hoàng 7:40, tổng 14:00. Không thay dòng nào ở trên | Hoàng quyết định bỏ, để thời gian còn lại cho phần mở đầu và hành trình (H46)

2026-12-21 | Hoàng | Part 1: slide 1.1 (bảng bài toán) và 1.2 (sơ đồ) thay bằng 7 slide dẫn dắt 1.1a–1.1g (server không tin được → một key cho mọi message → ratchet là gì → symmetric ratchet → DH ratchet → Double Ratchet → yêu cầu); Part 1 tăng 50 giây, tổng 14:50 | Nhiều bạn trong lớp chưa biết "ratchet" là gì, Part 1 cũ vào thẳng Double Ratchet quá đột ngột. Nguồn: H73

2026-12-21 | Hoàng | Uy nói từ đầu Part 2 (2.1 How we worked, 2.2 Version map) đến hết 2.6; Hoài Anh chỉ nói Part 1 (1.1a–1.1g, 1.3), câu cuối "Uy will now walk through our journey to the solution."; Hoài Anh 3:20, Uy 3:50, tổng vẫn 14:50, vẫn 3 lần đổi người. Thay dòng 2026-12-20 về chia phần thuyết trình (Hoài Anh Part 1 + đầu Part 2) | Phần của Hoài Anh nặng (8 slide Part 1 sau H73) trong khi phần của Uy ngắn. Nguồn: H76

2026-12-21 | Hoàng | Bỏ hẳn đánh số "Step 1–5" (và 4a/4b) khỏi slide và script: divider, tiêu đề, nhãn góc, mũi tên trên version map; section gọi theo nội dung (Certificates, KDF chains, A dead end, send_message function, Government copy, receive_message function); câu chuyển của Uy thành "Hoàng will now take over with sending and receiving, where his code comes in." | Số step là nhãn khán giả không cần nhớ, chỉ làm rối. Nguồn: H78

2026-12-21 | Hoàng | Slide Limits tách thành 4 slide (forged message, out-of-order, government, open question), mỗi slide có screenshot thật của dòng code gây ra vấn đề; slide câu hỏi mở chỉ nêu câu hỏi, không nêu cách sửa, nên lỗi thứ tự bước copy state của AI (H18) không còn trong bài nói (thay phần cuối dòng 2026-12-21 "Bỏ slide riêng When the AI was wrong") | Câu hỏi mở thì không nên lộ đáp án. Nguồn: H84, H86

2026-12-22 | Hoàng | Script đầy đủ (`deliverables/Script.pdf`, `script/full_script.md`) được sinh tự động từ 3 file part bằng `script/build_full_script.py`, không sửa tay; bỏ `script/script.md` (script cũ trước H31), `script/part3_hoang.pdf` và `slides/old-draft/`; bản tải về của Uy và Hoài Anh bỏ sau khi chép vào file part, `script/new/` đổi thành `script/notes/` | Một nguồn duy nhất cho mỗi câu nói, chạy lại khi ai đó sửa phần mình; dọn file cũ trùng lặp. Nguồn: H89

## Chênh lệch giữa kế hoạch và repo

Đối chiếu roadmap, `WORKFLOW.md` và repo thật, cập nhật ngày 2026-12-20. Tag đã push không sửa lại; chênh lệch được ghi ở đây và giải thích trong slide journey.

| # | Nội dung | Kế hoạch (roadmap / `WORKFLOW.md`) | Thực tế trong repo | Xử lý |
|:--|:--|:--|:--|:--|
| 1 | Tag `v1` | Annotated tag sau khi xong certificates, pass test 1, 6, 11; khởi tạo session làm sau `v1` | Lightweight tag trên merge commit của PR #3 (`c8ec44a`), message là message của merge commit; gồm cả certificates lẫn khởi tạo session; pass test 1, 6, 11 | Giữ tag. `v1` = certificates + khởi tạo session |
| 2 | Tag `v2` | Một symmetric chain một chiều, chưa DH ratchet; pass các test một chiều (2, 3, 9); tag tối thứ Bảy | Merge commit của PR #4 (`f888260`): chỉ có `kdf_ck`, `kdf_rk` (thiếu `self`, chưa được gọi); pass test 1, 6, 11 như message của tag ghi; tag ngày Chủ nhật | Giữ tag. Bỏ qua bước "chain một chiều", đi thẳng lên DH ratchet đầy đủ ở `v3` |
| 3 | `gov_wrap` | Viết riêng ngày thứ Bảy trên `hoang/gov`, nối vào `send_message` ngày Chủ nhật; không có tag riêng, nằm trong `v3` | Branch `hoang/government`, PR #5 mở Chủ nhật, merge sau `v2` → tag `v2.1`; bản trong PR #5 mã hoá đúng `mk` (bytes); lỗi `.hex()` chỉ xuất hiện trong working copy khi nối vào `send_message` và được sửa trước khi commit (đính chính ngày 2026-12-20) | Thứ tự viết đúng kế hoạch; chỉ thêm tag `v2.1`. Lỗi `.hex()` là một bước journey |
| 4 | `send_message`, `receive_message` | Hoài Anh viết trên branch `ratchet`, Uy pair | Hoàng viết trên `hoang/sending-receiving` | Đã ghi quyết định ngày 2026-12-20 |
| 5 | Tag `v3` | Tag trên `main` sau khi merge; pass test 1–16 | Tag trên commit cuối của `hoang/sending-receiving` khi mở PR; pass test 1–18 | Đã ghi quyết định ngày 2026-12-20 |
| 6 | Key root key trong state | `RK` (quyết định state 2026-12-19) | Code của Uy và dòng quyết định của Uy dùng `"rk"`; `v3` đổi thành `"RK"` | Đã ghi quyết định đổi tên ngày 2026-12-20 |
| 7 | `kdf_ck`, `kdf_rk` | Một bản mỗi hàm | `messenger.py` có hai bản: bản của PR #4 ở đầu class (thiếu `self`) và bản có `self` ở cuối class; Python dùng bản ở cuối | Dọn ở `v4`: giữ một bản, có `self` (cần Hoài Anh đồng ý) |
| 8 | Chỗ đặt file prompt | `prompts/U01.md`, `A01.md`, `H01.md` (phẳng) | Mỗi người một folder (`prompts/Uy/`, `prompts/Hoai Anh/`, `prompts/Hoang/`), prompt chung ở `prompts/Planning Prompts/` | `WORKFLOW.md` đã cập nhật theo thực tế |
| 9 | Experiments | File phẳng `E<NN>_name.py` + `E<NN>_output.txt`; E02–E10 là experiment bảo mật | Folder theo experiment kèm ảnh chụp; E02–E05 là test phát triển (send, receive, gov wrap, conversation); comment đầu file E03 ghi nhầm "E02" | Đã ghi quyết định ngày 2026-12-20; `experiments/README.md` cần cập nhật theo cấu trúc folder |
| 10 | Người thuyết trình | Bảng chia vai trong roadmap: Uy Part 1, Hoài Anh Part 2 | Quyết định ngày 2026-12-19 và bảng slides trong roadmap: Hoài Anh Part 1, Uy Part 2; từ 2026-12-20: Hoàng mở đầu, Hoài Anh Part 1 + đầu Part 2, Uy 2.3–2.6; từ 2026-12-21: Hoàng step 4–5, recap, 2.11 + Part 3 (3 lần đổi người) | Theo quyết định ngày 2026-12-19, 2026-12-20 và 2026-12-21 |
| 11 | Test 17, 18 (bonus) | Có thể pass mà không cần bonus vì message vẫn đến đúng thứ tự | Pass ở `v3` mà chưa làm skipped message keys | Đúng như roadmap dự đoán; bonus cần out-of-order test tự viết |

## 2026-12-20 (Chủ nhật)

2026-12-20 | Uy | Tạo script experiment độc lập `experiments/task_a.py` kiểm tra riêng phần Task A (7 checks: format cert, verify/store cert, 5 case giả mạo `ValueError("Tampering detected!")`, thiếu cert khi init session, state sender/receiver, khớp khóa `rk` & `CKs`/`CKr`, ratchet key mới mỗi session); nhận `src` qua `sys.argv[1]` | Kiểm chứng Task A trước khi Hoài Anh merge `send_message`/`receive_message`; tuân quy ước `git worktree` trong `WORKFLOW.md`. Nguồn: U19, U20


## Chưa chốt

- ~~Thứ tự argument của `hkdf`~~: đã thống nhất `hkdf(dh_output, rk, "ratchet")` (dòng của Uy và Hoài Anh ngày 2026-12-19, 2026-12-20).
- Hai hằng số c1, c2 dùng trong `kdf_ck`: code đang dùng `"1"` và `"2"` (dòng của Hoài Anh ngày 2026-12-20), nhóm chưa xác nhận.
- Giữ bản `kdf_ck` / `kdf_rk` nào (mục 7 ở trên).

