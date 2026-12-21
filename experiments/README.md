# Experiments (appendix A2)

Code và lệnh để kiểm tra trong lúc phát triển, **ngoài** `tests/test_messenger.py`, kèm output và ảnh chụp màn hình. Mỗi experiment kiểm tra một phần nhỏ (một function, hoặc một tính chất bảo mật) và chạy được mà không cần các phần còn lại đã xong.

## Cấu trúc

```text
experiments/
  README.md                      file này: danh sách experiment
  E01_tests_v1.txt               output của bộ test gốc ở mỗi tag (T12 trong WORKFLOW.md)
  E02_send_message.py            script của experiment
  E02_output_v2.txt              output, mỗi version một file
  screenshots/
    E02_v2.png                   ảnh chụp terminal: thấy cả lệnh lẫn output
```

## Quy ước

- Tên file: `E<NN>_<function hoặc tính chất>.py`, output `E<NN>_output_<tag>.txt`, ảnh `screenshots/E<NN>_<tag>.png`. Số `NN` không dùng lại.
- Script nhận đường dẫn tới folder `src` (mặc định `src`), để chạy được trên version cũ bằng `git worktree`.
- Không import `tests/test_messenger.py`. Cần gì (ví dụ cách government giải mã) thì viết lại trong script bằng các hàm của `lib.py`.
- Giữ script ngắn (khoảng 20 dòng): một script trả lời một câu hỏi, in ra giá trị để người xem tự thấy đúng hay sai. Cần kiểm tra thêm tính chất khác thì viết script mới (E03, E04, ...).
- Ghi trong README (cột "Kiểm tra gì") output đúng trông như thế nào.

## Chạy và lưu evidence

```bash
source .venv/bin/activate

# Version hiện tại
python3 experiments/E02_send_message.py 2>&1 | tee experiments/E02_output_v2.txt

# Version cũ
git worktree add ../ratchet-v1 v1
python3 experiments/E02_send_message.py ../ratchet-v1/src 2>&1 | tee experiments/E02_output_v1.txt
git worktree remove ../ratchet-v1
```

Ở dòng đầu file output, ghi lệnh đã chạy và tag (slide A2 cần cả command lẫn output). Chụp màn hình terminal sao cho thấy cả lệnh lẫn kết quả, lưu vào `screenshots/`. Commit script, output và ảnh cùng nhau.

## Danh sách

| ID | Kiểm tra gì | Function | Lệnh | Kết quả |
|:--|:--|:--|:--|:--|
| E01 | Bộ test gốc ở mỗi tag | tất cả | `cd tests && python3 test_messenger.py` | `E01_tests_<tag>.txt` |
| E02 | `send_message` một mình: Alice gửi một message, government giải mã lại. Đúng thì in ra `message key length: 32` và `decrypted: hello bob` | `send_message`, `gov_wrap`, `kdf_ck` | `python3 experiments/E02_send_message.py [src]` | chưa chạy |
| E06 | Tạo và xác thực certificate (hợp lệ + giả mạo). Đúng thì in ra `cert fields: ['public_key', 'username']`, `has private key: False`, `stored bob cert: True`, `tampered cert rejected: Tampering detected!` | `generate_certificate`, `receive_certificate` | `python3 experiments/E06_certificates/E06_certificates.py [src]` | `E06_certificates/E06_output_v3.txt` |
| E07 | Khởi tạo session cho sender và receiver đầu tiên (Signal spec 3.3) và đối chiếu khóa sau bước DH đầu tiên. Đúng thì cả 5 dòng đều in `True` | `_init_sender_session`, `_init_receiver_session` | `python3 experiments/E07_session_init/E07_session_init.py [src]` | `E07_session_init/E07_output_v3.txt` |
