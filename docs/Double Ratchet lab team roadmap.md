# Double Ratchet lab: team roadmap

Dec 19, 2026 · @Len

## Summary

Mình có khoảng 3 ngày rưỡi cho project này. kế hoạch là mình sẽ cố gắng làm hết 16 test (trong file zip thầy gửi) trước đêm Chủ nhật, còn Thứ 2 thì mình sẽ chỉ làm slide và chuẩn bị một số câu hỏi cho buổi defend thôi. Sáng thứ 3 thì mình có thể rehearse lại một tẹo nếu ae rảnh. Test 17 và 18 là bonus test thì mình có thể làm nếu như còn thời gian, không thì thôi.

Theo thông tin của thầy thì điểm sẽ được đánh giá như sau:

- Test: 20%
- Slides: 30%
- Oral Defense: 50%

Nửa số điểm sẽ rơi vào phần bảo vệ trên lớp, mình cần hiểu code và hiểu cả code của teammate nữa. Trong quá trình làm thì có thể nói ra phần dead ends, tất cả những gì không được ghi chép trong PDF thì bị coi là “không tồn tại” nên mình nên log lại mọi thứ từ bước 1.

| Deliverable | Yêu cầu từ | Ghi chú |
| --- | --- | --- |
| `messenger.py` | Handout | Đây là file duy nhất mình chỉnh sửa |
| `Answers.pdf` | Handout | Trả lời cho 6 câu hỏi, ngắn gọn trong vài dòng. |
| `Members.txt` | Handout | Thành viên nhóm |
| `slides.pdf` kèm appendix A1, A2, A3 | Bài đăng trên Teams và template | 1 File slide dưới định dang PDF, có thể được dùng AI nhưng phải nêu ra. |
| Thuyết trình trên lớp | Bài đăng trên Teams | Thuyết trình trong tối đa 15 phút |

## Agenda buổi họp 9h sáng (45 phút)

Kết thúc buổi họp, cả nhóm phải có: roles đã chốt, một shared repo, và per-contact state đã được ghi lại rõ ràng.

1. **Deadline và cách chấm điểm (5 phút).** Cùng đọc phần Summary. Thống nhất rằng oral defense là ưu tiên số một.
2. **Phân vai (10 phút).** Chốt cách chia việc ở phần Roles bên dưới, hoặc đổi vai nếu cần. Điền tên từng người vào bảng.
3. **Setup (10 phút).** Một người tạo Git repo từ starter code và tag `v0`. Mọi người clone repo, chạy `pip install -r requirements.txt`, rồi chạy `python3 tests/test_messenger.py`. Tạo hai folder `prompts/` và `experiments/`.
4. **Thiết kế chung (15 phút).** Thống nhất state của mỗi contact gồm những gì. Signal spec (section 3.2) đã đặt tên sẵn các field: DHs, DHr, RK, CKs, CKr, Ns, Nr, PN. Quyết định nhóm cần field nào và ai set field nào. Ghi quyết định vào `DECISIONS.md`.
5. **Lịch check-in (5 phút).** Chốt ba buổi call ngắn lúc 21h tối thứ Bảy, Chủ nhật và thứ Hai để có thể check tiến độ.

**Trước 13h hôm nay:** mọi người đọc section 1 đến 3 của [Signal Double Ratchet specification](https://signal.org/docs/specifications/doubleratchet/).

## Roles và ownership

Mỗi function sẽ có một owner là người sẽ code ra function và một reviewer là người sẽ review và hiểu từng dòng của function trước khi nó được merge. Việc phân chia người viết hàm sẽ được chia giống với việc chia task trước đó mình có nhắn trên nhóm messenger mà mọi người đều đã nhận đó.

| Thành viên | Viết code | Review | Câu hỏi | Thuyết trình |
| --- | --- | --- | --- | --- |
| Uy | `generate_certificate`, `receive_certificate`, khởi tạo session cho người gửi và người nhận đầu tiên (test 1, 6, 11) | `kdf_ck`, `kdf_rk`, `send_message`, `receive_message` | Q2, Q4, Q6 | Part 1: bài toán |
| Hoài Anh | `kdf_ck`, `kdf_rk`, `send_message`, `receive_message`, header (test 2–4, 7–10, 12–15) | Certificates và khởi tạo session | Q1, Q3 | Part 2: hành trình (journey) |
| Hoàng | Viết `gov_wrap` rồi nối vào `send_message` (test 5, 16), script cho các experiment, evidence log, appendix | Certificates và government copy | Q5 | Part 3: giải pháp cuối và giới hạn |

Hoài Anh viết cả `send_message` lẫn `receive_message`, nên hai phía luôn derive ra cùng một bộ key. Phần khởi tạo session của Uy quyết định state ban đầu của mỗi contact, vì vậy cả nhóm phải chốt các field của state trong buổi họp 9h. Khi đó Hoài Anh có thể dùng placeholder mà không phải chờ. Task B lớn hơn Task A nhiều, nên làm xong certificates thì Uy chuyển sang review và pair với Hoài Anh.

## Timeline theo từng ngày

Mốc quan trọng nhất là 21h tối Chủ nhật: pass hết test 1 đến 16. Sau mốc đó chỉ còn evidence, slides và luyện tập. Nếu thứ Hai có lịch học, dời việc của thứ Hai sang buổi tối nhưng vẫn giữ các gate.

*Diagram: Test 1–16 phải pass trước tối Chủ nhật; sau đó là evidence và luyện tập (Bốn ngày, ba gate vào buổi tối)*

Mỗi gate được kiểm tra ở buổi call tối hôm đó. Gate Chủ nhật quyết định thứ Hai dành cho evidence hay phải tiếp tục sửa code.

### Thứ Bảy 19/12: khởi động và certificates

- [ ] 09:00 Họp nhóm (xem agenda ở trên)
- [ ] Cả nhóm: đọc Signal spec section 1 đến 3 trước 13h
- [ ] Uy: certificates, pass test 1, 6, 11, tag `v1`; sau đó khởi tạo session cho người gửi và người nhận đầu tiên
- [ ] Hoài Anh: `kdf_ck`, kdf\_rk và một symmetric chain một chiều (dùng placeholder cho phần session)` ,  `tag `v2`
- [ ] **Hoàng: setup prompt log và các folder experiment; viết `gov_wrap` trên branch `hoang/gov` và tự kiểm tra bằng cách giải mã giống `gov_decrypt` trong file test; chạy `question_6_code.py` ba lần và lưu output**
- [ ] 21:00 Check-in

### Chủ nhật 20/12: full ratchet

- [ ] Hoài Anh: DH ratchet trong `send_message` và `receive_message`, nối với phần khởi tạo session của Uy, pass test 2–4, 7–10, 12–15, tag `v3`
- [ ] Uy: review và pair với Hoài Anh trên branch `ratchet`; bắt đầu nháp Q2, Q4 (forward secrecy, break-in recovery)
- [ ] Hoàng: cùng Hoài Anh nối `gov_wrap` vào `send_message`; pass test 5 và 16; viết script cho experiment E02 đến E07
- [ ] Buổi tối: mỗi người đọc toàn bộ `messenger.py` và viết ba câu hỏi cho hai người còn lại
- [ ] 21:00 Check-in và code freeze cho phần bắt buộc

### Thứ Hai 21/12: evidence, answers và slides

- [ ] Buổi sáng: chạy mọi experiment trên đúng tag của nó và lưu output thật
- [ ] Buổi sáng: viết nháp câu trả lời cho sáu câu hỏi
- [ ] 12:00 Bonus gate: chỉ làm bonus trên một branch riêng nếu `v3` đã freeze và pass hết
- [ ] Buổi chiều: slides bản nháp, export appendix A1 đến A3
- [ ] 21:00 Chạy thử toàn bộ bài thuyết trình, bấm giờ 15 phút

### Thứ Ba 22/12: rehearse và nộp bài

- [ ] Buổi sáng: sửa slides, cross-quiz cho oral defense
- [ ] Buổi sáng: export `slides.pdf`, `Answers.pdf`, `Members.txt`; nộp bài; copy sang hai laptop và một USB
- [ ] Buổi chiều: thuyết trình

## Code plan: các version và test

Mình build theo từng version nhỏ có tag, để slides có một version map thật. Mỗi tag là một commit có thể checkout trực tiếp trong buổi defense.

| Tag | Thêm gì | Test cần pass |
| --- | --- | --- |
| `v0` | Starter code gốc, chưa sửa gì | Chưa có |
| `v1` | Certificates: tạo, verify, lưu | 1, 6, 11 |
| `v2` | Một symmetric chain, chưa có DH ratchet | Các test một chiều, ví dụ 2, 3, 9 |
| `v3` | DH ratchet cả hai chiều, khởi tạo session, government copy | 1 đến 16 |
| `v4` | Dọn dẹp: xoá key cũ, kiểm tra storage, review code | 1 đến 16, cùng các experiment |
| `v5` (optional) | Skipped message keys cho message đến trễ hoặc sai thứ tự | Out-of-order test do nhóm tự viết |

Version nào fail hoặc bị bỏ dở vẫn được tag (ví dụ `v2b`). Template tính cả dead end là evidence.

Chạy test trong folder `tests``/` bằng `python3 test_messenger.py`. Test 17 và 18 được đánh dấu extra credit, nhưng message vẫn đến tay người nhận đúng thứ tự gửi. Một design xử lý theo thứ tự có thể đã pass hai test này, nên bonus cần một out-of-order test do nhóm tự viết. Viết test đó trước khi bắt đầu `v5`.

## Các lỗi dễ mắc (đọc từ tests)

Các điểm này lấy từ `tests/test_messenger.py` và `lib.py`. Nếu phát hiện muộn, mỗi lỗi có thể tốn vài tiếng.

- **Error message phải đúng từng chữ.** Test 6 cần một `ValueError` có message đúng là `Tampering detected!`.
- **CA ký cái gì.** Test ký `str(certificate)`. Verify đúng chuỗi đó bằng `verify_with_ecdsa`.
- **Header chính là authenticated data.** Cả mình và government đều decrypt với `str(header)` làm AD. Build xong toàn bộ header, gồm cả IV và các field của government, rồi mới encrypt. Không được sửa header sau đó.
- **Message key phải là bytes.** Government dùng `mk` sau khi decrypt làm AES key luôn, nên `mk` phải là key 32 byte từ `hmac_to_aes_key`.
- **Thứ tự argument của HKDF.** `hkdf(input_key, salt, info_str)`: quyết định root key và DH output đặt vào chỗ nào, đối chiếu với spec, rồi ghi vào `DECISIONS.md`.
- **Khởi tạo không đối xứng.** Người gửi đầu tiên tạo một ratchet key pair mới. Người nhận đầu tiên dùng key pair trong certificate của mình. Hai bên phải ra cùng một root key.
- **Replay (test 7).** Nhận cùng một message hai lần phải raise error. Nếu làm bonus, skipped key phải bị xoá sau khi dùng, nếu không replay sẽ lọt qua mà không báo lỗi.
- **Sai người nhận (test 8).** Alice nhận được message mà Bob gửi cho Claire. Message đó phải decrypt fail.
- **Mỗi test giới hạn 5 giây.** Tạo key P-384 là bước chậm nhất, nên đừng tạo key pair thừa.
- **Storage.** State của một contact không được tăng theo số message: không giữ list các key cũ.
- **Chỉ dùng library.** Chỉ dùng các hàm trong `lib.py`: `hmac_to_aes_key` cho message key, `hmac_to_hmac_key` cho chain key tiếp theo, và một IV mới từ `gen_random_salt()` cho mỗi lần encrypt.

## Quy tắc evidence: prompts, experiments, Git

Lưu evidence ngay lúc nó xảy ra, không bao giờ dựng lại sau. Appendix cần ba phần, và ngày tháng giữa các phần phải khớp nhau.

| Appendix | Gồm gì | Lưu ở đâu | Quy tắc |
| --- | --- | --- | --- |
| A1: prompts | Từng prompt và câu trả lời của AI, nguyên văn | `prompts/U01.md` (Uy), `A01.md` (Hoài Anh), `H01.md` (Hoàng), ... | Dòng đầu: ID, ngày, ai hỏi, tool, version, share link |
| A2: experiments | Command thật và output thật, dạng text | `experiments/E01_name.py` và `E01_output.txt` | Ghi rõ đã checkout tag nào |
| A3: Git log | Các commit kèm tag và ngày | Trong repo | Tên tác giả thật; `git log --decorate --date=short` |

Giữ thêm file `DECISIONS.md`: mỗi quyết định một dòng, kèm ngày và lý do.

- **Chat này cũng tính.** Kế hoạch được làm cùng Claude, nên mỗi cặp prompt/answer trong chat đó là một file: `P01.md`, `P02.md`, ..., kèm ngày giờ.
- **Lỗi của AI.** Template yêu cầu ít nhất một lỗi của AI và cách nhóm phát hiện ra. Lưu lại mọi câu trả lời của AI làm fail test hoặc trái với spec. Không được bịa ra.
- **Dead ends.** Tag lại và làm một step slide cho mỗi dead end.

## Các experiment cần chạy

Mười experiment này tạo bảng evidence cho slides và cho bốn trong sáu câu trả lời số liệu thật. Hoàng viết script; ai phụ trách phần code liên quan thì chạy và kiểm tra.

| ID | Chứng minh điều gì | Cách làm | Dùng cho |
| --- | --- | --- | --- |
| E01 | Mỗi version pass những test nào | Chạy file test ở từng tag; lưu output | Bảng experiments |
| E02 | Header bị sửa thì bị phát hiện | Sửa một field trong header sau khi gửi; bên nhận phải raise error | Part 3 |
| E03 | Ciphertext bị sửa thì bị phát hiện | Lật một bit của ciphertext | Part 3 |
| E04 | Replay bị từ chối | Gửi cùng một message hai lần | Part 3 |
| E05 | Storage không tăng | Gửi 1.000 message; in kích thước state của một contact ở mốc 10, 100, 1.000 | Kiểm tra quy tắc |
| E06 | Forward secrecy | Copy state của Bob sau message n; thử decrypt message n-1 bằng state đó | Q2, Q4 |
| E07 | Break-in recovery | Copy state của Alice; decrypt các message tiếp theo của Alice cho đến khi Bob trả lời bằng DH key mới, sau đó phải fail | Q2 |
| E08 | Government đọc được mọi message | Chạy `gov_decrypt` trên từng message của một cuộc hội thoại | Q5 |
| E09 | So sánh ECDSA và RSA | Chạy `question_6_code.py` ba lần; lập bảng thời gian và độ dài | Q6 |
| E10 | Đoạn hội thoại về mã tủ (locker) | Chạy lại đoạn chat 5 message và in độ dài của từng sending chain | Q3 |

E06 và E07 copy client object (ví dụ bằng `copy.deepcopy`) để đóng vai Mallory. Các script này để trong `experiments/`, không để trong `messenger.py`.

## Dàn ý slides và người thuyết trình

Bộ slides đi theo ba phần của template, cộng thêm appendix, trong 15 phút. Mỗi người phụ trách một phần, nhưng ai cũng phải trình bày được bất kỳ phần nào.

| Part | Người trình bày | Thời gian | Nội dung slides |
| --- | --- | --- | --- |
| 1. Bài toán | Hoài Anh | 3 phút | Bảo vệ cái gì và trước ai (kẻ nghe lén, kẻ trộm key trên điện thoại, government); hai mục tiêu forward secrecy và break-in recovery; những câu hỏi phải trả lời trước khi code |
| 2. Hành trình (journey) | Uy | 7 phút | Version map `v0` đến `v4`; mỗi mũi tên một step slide (Problem, Prompt, AI said, We did, Result); một dead end; một lỗi của AI; bảng experiments; prompt của nhóm đã thay đổi thế nào |
| 3. Giải pháp cuối | Hoàng | 4 phút | Một hình vẽ toàn bộ design (root chain, sending và receiving chain, government copy); “bỏ một phần thì attack nào thành công?”; giới hạn và câu hỏi còn mở |
| Appendix | Hoàng tổng hợp | Không trình bày | A1 prompts, A2 output của experiment, A3 Git log; thêm câu trả lời sáu câu hỏi nếu thầy muốn để trong PDF |

Các giới hạn nên có một slide riêng: message phải đến đúng thứ tự (trừ khi làm bonus), mình tin tưởng certificate authority, và government key là một key duy nhất mở được mọi message.

## Chuẩn bị oral defense

Defense chiếm 50% số điểm, và theo template thầy sẽ kiểm tra ba thứ. Cả nhóm luyện từng thứ trước thứ Ba.

| Thầy có thể hỏi | Cách chuẩn bị |
| --- | --- |
| Giải thích bài toán mà không nhìn slides | Mỗi người tự nói to trong 2 phút, vào Chủ nhật và thứ Ba |
| Chạy lại một bước trong journey và giải thích vì sao prompt tiếp theo thay đổi | Thử trước `git checkout v2` và một lệnh experiment trên laptop dùng để thuyết trình; mỗi người kể được câu chuyện của hai bước bất kỳ |
| Giải thích bất kỳ dòng nào của code cuối, kể cả code của teammate | Cross-quiz: mỗi người chọn năm dòng trong `messenger.py` và nhờ một người khác giải thích |

Ai cũng phải giải thích được mà không cần ghi chú: symmetric ratchet, DH ratchet, cách khởi tạo session, vì sao header phải được authenticate, và government copy hoạt động thế nào. Luyện nói to cả sáu câu trả lời.

## Rủi ro và câu hỏi còn mở

Rủi ro lớn nhất là DH ratchet bị trễ quá tối Chủ nhật, vì mọi việc của thứ Hai đều phụ thuộc vào nó.

| Rủi ro | Dấu hiệu sớm | Phương án dự phòng |
| --- | --- | --- |
| DH ratchet chưa chạy được lúc 21h Chủ nhật | Chiều Chủ nhật test 4 vẫn fail | Sáng thứ Hai cả ba người cùng làm; bỏ bonus |
| Chỉ một người hiểu ratchet | Reviewer không giải thích được một dòng code | Chưa merge cho đến khi giải thích được; cross-quiz tối Chủ nhật |
| Thiếu evidence hoặc phải dựng lại từ trí nhớ | File prompt còn trống lúc check-in | Log ngay lúc làm; kiểm tra ở mỗi buổi check-in |
| Bonus chiếm hết ngày thứ Hai | Sau 12h vẫn đang làm bonus | Gate cứng lúc trưa thứ Hai |
| Laptop hoặc máy chiếu hỏng | Không có | PDF trên hai laptop và một USB |

**Câu hỏi gửi thầy hôm nay:**

- [ ] Deadline nộp bài là khi nào: trước buổi học thứ Ba, hay một giờ cụ thể?
- [ ] 15 phút có tính cả phần hỏi đáp không?
