1. Input / Output từng chức năng

| Chức năng | Input | Output trường hợp thường | Trường hợp bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | không có | Mỗi yêu cầu một dòng `mã \| số điện thoại \| số tiền`, theo thứ tự gửi, cuối là số đang chờ | Hàng trống: `Hàng đợi trống.` |
| 2. Gửi yêu cầu | số điện thoại, số tiền | `Đã nhận YCxxxxx: <số tiền>đ.`, yêu cầu vào cuối hàng | SĐT không đủ 10 chữ số hoặc không bắt đầu bằng 0: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Số tiền không phải số nguyên từ 1.000 đến 50.000.000: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000`. Khi lỗi, không thêm yêu cầu và không tăng mã |
| 3. Xử lý yêu cầu | số nguyên dương k | In k yêu cầu đầu hàng (đã lấy ra) và số còn chờ | k lớn hơn số đang chờ: xử lý hết. k không phải số nguyên dương: `Lỗi: k phải là số nguyên dương`. Hàng trống: `Hàng đợi trống.` |
| 4. Đo | không có | Bảng thời gian của ba cách và số byte của list, deque | Số đo thay đổi theo máy |
| 5. Thoát | không có | `Tạm biệt!` | Ctrl+D, Ctrl+C cũng thoát, không báo lỗi |
| Menu | lựa chọn 1-5 | Chạy chức năng tương ứng | Lựa chọn khác: `Lỗi: Vui lòng chọn từ 1 đến 5` |

 2. Luồng chương trình

```
queue = make_queue()
lặp:
    in menu, đọc lựa chọn
    1: in từng yêu cầu trong queue.requests
    2: đọc SĐT, số tiền -> add_request (kiểm tra SĐT, kiểm tra tiền, tạo mã, append)
    3: nếu hàng trống thì báo; ngược lại đọc k -> check_count -> process_requests (popleft tối đa k lần)
    4: với n = 20000, 40000, 80000: dựng hàng đợi, rồi chỉ tính giờ phần lấy hết
    5: thoát
    lỗi nhập (ValueError): in "Lỗi: ..." và quay lại menu
```

Các hàm trong `thanh_toan.py` không gọi `input()`, `print()`. Dữ liệu sai được báo bằng `ValueError`, `main.py` bắt lỗi và in ra.

 3. Độ phức tạp

| Thao tác | Lấy 1 phần tử | Lấy hết n phần tử | Lý do |
|---|---|---|---|
| `list.pop(0)` | O(n) | O(n²) | Mọi phần tử phía sau phải dịch lên một ô |
| `LinkedQueue.dequeue` | O(1) | O(n) | Chỉ đổi con trỏ `head` |
| `deque.popleft` | O(1) | O(n) | deque lưu theo từng khối, lấy ở đầu không phải dịch phần tử |

 4. Số đo trên máy chạy thử

Python 3.13.18, Linux, máy ảo 2 CPU.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | 26.9 | 2.0 | 0.4 |
| 40000 | 114.7 | 4.4 | 0.8 |
| 80000 | 522.4 | 7.6 | 1.6 |

Khi n tăng gấp đôi:

| Bước | list.pop(0) | LinkedQueue | deque |
|---|---:|---:|---:|
| 20000 → 40000 | ×4.3 | ×2.2 | ×2.0 |
| 40000 → 80000 | ×4.6 | ×1.7 | ×2.0 |



 5. Bộ nhớ (80.000 phần tử)

| Cấu trúc | Số byte | Cách đo |
|---|---:|---|
| list | 640.056 | `sys.getsizeof` |
| deque | 660.760 | `sys.getsizeof` |
| LinkedQueue | khoảng 7.040.000 | `tracemalloc` (đo thêm để so sánh) |

- list và deque gần bằng nhau, deque nhiều hơn khoảng 3%. Cả hai số chưa tính bộ nhớ của bản thân các giá trị được chứa.
- `sys.getsizeof(LinkedQueue)` chỉ tính đối tượng bọc ngoài, không tính các nút, nên phải đo bằng `tracemalloc`. Mỗi nút tốn khoảng 88 byte, cả hàng đợi tốn hơn deque khoảng 11 lần.

 6. So sánh LinkedQueue tự cài và deque

| Tiêu chí | LinkedQueue | deque |
|---|---|---|
| Tốc độ | O(1), nhưng chậm hơn vì chạy bằng mã Python và tạo một nút cho mỗi phần tử | O(1), nhanh nhất vì được viết bằng C |
| Bộ nhớ | Tốn nhiều do mỗi phần tử là một đối tượng | Gọn, gần bằng list |
| Công sức bảo trì | Phải tự viết, tự kiểm thử (dễ quên cập nhật `tail` khi hàng trống) | Có sẵn trong thư viện chuẩn |
| Ưu điểm riêng | Hiểu rõ cách hàng đợi hoạt động, tùy biến được nút | Có sẵn `append`, `popleft`, `len`, duyệt |

 7. Kết luận cho MoMo

Nên dùng `collections.deque`:

- Không dùng `list.pop(0)`: giờ cao điểm hàng đợi càng dài thì càng chậm theo bình phương.
- `LinkedQueue` giải quyết được độ phức tạp nhưng chậm hơn, tốn bộ nhớ hơn và phải tự bảo trì.
- `deque` nhanh nhất, gọn và không cần viết thêm mã.
