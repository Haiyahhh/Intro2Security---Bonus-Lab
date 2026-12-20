# DECISIONS

Mỗi dòng là một quyết định: `ngày | ai quyết định | quyết định | lý do hoặc nguồn`.
Chỗ `<...>` là phần cần điền từ buổi họp trước khi commit.

## 2026-12-19 (thứ Bảy)

2026-12-19 | Cả nhóm | Chia việc theo Task A/B/C: Uy viết certificates và khởi tạo session (test 1, 6, 11; Q2, Q4, Q6); Hoài Anh viết `kdf_ck`, `kdf_rk`, `send_message`, `receive_message` (test 2–4, 7–10, 12–15; Q1, Q3); Hoàng viết `gov_wrap`, experiments, evidence (test 5, 16; Q5) | Một người viết cả send lẫn receive thì hai phía luôn derive cùng một bộ key; Uy review và pair với Hoài Anh sau khi xong Task A. Nguồn: P06

2026-12-19 | Hoàng | Viết lại `gov_wrap` từ đầu; tag `v0` là starter code gốc| `gov_wrap` viết ban đầu thuần sử dụng AI mà không có phần kiểm chứng do cần làm lại từ đầu để có thể theo dõi tiến độ và ghi chép prompts. Nguồn: P08

2026-12-19 | Cả nhóm | State của mỗi contact trong `self.conns[name]` gồm: DHs, DHr, RK, CKs, CKr | Tên field theo Signal spec section 3.2; bỏ Ns, Nr, PN vì chưa làm bonus. Nguồn: P09

2026-12-19 | Cả nhóm | Giá trị ban đầu sau khi khởi tạo session: người gửi đầu tiên <...>; người nhận đầu tiên <...> | Handout phần "Starting a session"; Signal spec section 3.3

2026-12-19 | Cả nhóm | Kiểu dữ liệu: key là `bytes`; key pair là dict `{"public", "private"}` từ `generate_eg()` | Để placeholder của Hoài Anh khớp với code của Uy

2026-12-19 | Cả nhóm | Tên field trong header cho ratchet public key: `<tên>` | Phía send và receive phải dùng cùng một tên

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

## Chưa chốt

- Thứ tự argument của `hkdf` (root key và DH output đặt ở đâu): Uy và Hoài Anh chốt sau khi đọc Signal spec section 5.2.
- Hai hằng số c1, c2 dùng trong `kdf_ck`.

