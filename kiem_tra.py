import os
import subprocess
import sys
from pathlib import Path

import thanh_toan as tt


def raises_value_error(func, *args):
    """Trả về True nếu gọi hàm thì báo ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def test_queue():
    """Hàng mẫu và gửi yêu cầu."""
    queue = tt.make_queue()
    assert len(queue.requests) == 4
    request = tt.add_request(queue, "0977123456", "300000")
    assert request == ("YC00005", "0977123456", 300000)
    assert queue.requests[-1] == request
    assert tt.money(2500000) == "2.500.000đ"


def test_invalid_data():
    """Dữ liệu sai bị từ chối và không làm đổi hàng đợi."""
    queue = tt.make_queue()
    for phone in ["", "977123456", "1977123456", "09771234ab"]:
        assert raises_value_error(tt.add_request, queue, phone, "1000")
    for amount in ["", "abc", "-5000", "999", "50000001", "1000.5"]:
        assert raises_value_error(tt.add_request, queue, "0977123456", amount)
    for k in ["", "0", "-1", "abc", "1.5"]:
        assert raises_value_error(tt.check_count, k)
    assert len(queue.requests) == 4
    # Hai giá trị biên phải được chấp nhận
    tt.add_request(queue, "0977123456", "1000")
    tt.add_request(queue, "0977123456", "50000000")


def test_order():
    """Xử lý đúng thứ tự, k lớn hơn số yêu cầu thì xử lý hết."""
    queue = tt.make_queue()
    codes = [r[0] for r in tt.process_requests(queue, 2)]
    assert codes == ["YC00001", "YC00002"]
    codes = [r[0] for r in tt.process_requests(queue, 100)]
    assert codes == ["YC00003", "YC00004"]
    assert tt.process_requests(queue, 1) == []


def test_structures():
    """LinkedQueue đúng thứ tự, các hàm đo chạy được."""
    linked = tt.LinkedQueue()
    for i in range(3):
        linked.enqueue(i)
    assert [linked.dequeue() for _ in range(3)] == [0, 1, 2]
    assert linked.is_empty()
    linked.enqueue(9)  # dùng lại được sau khi đã trống
    assert linked.dequeue() == 9
    for func in (tt.time_list, tt.time_linked_queue, tt.time_deque):
        assert func(1000) >= 0
    list_bytes, deque_bytes = tt.memory_sizes(1000)
    assert list_bytes > 0 and deque_bytes > 0


def test_menu():
    """Chạy main.py, gõ một loạt lựa chọn có cả dữ liệu sai."""
    keys = ["1", "2", "0977123456", "300000", "2", "977123456", "1000",
            "2", "0977123456", "999", "3", "abc", "3", "100", "3",
            "9", "4", "5"]
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py"))],
        input="\n".join(keys) + "\n",
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    for message in [
        "Đang chờ: 4 yêu cầu",
        "Đã nhận YC00005: 300.000đ.",
        "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0",
        "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000",
        "Lỗi: k phải là số nguyên dương",
        "Hàng đợi trống.",
        "Lỗi: Vui lòng chọn từ 1 đến 5",
        "n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)",
        "80000 phần tử: list",
        "Tạm biệt!",
    ]:
        assert message in result.stdout, f"Thiếu thông báo: {message}"


def main():
    # Để Windows in được tiếng Việt
    sys.stdout.reconfigure(encoding="utf-8")
    tests = [test_queue, test_invalid_data, test_order,
             test_structures, test_menu]
    passed = 0
    for number, test in enumerate(tests, start=1):
        try:
            test()
            print(f"Mục {number} - {test.__doc__} ĐẠT")
            passed += 1
        except Exception as error:
            print(f"Mục {number} - {test.__doc__} LỖI: {error!r}")
    print(f"Kết quả: {passed}/{len(tests)} mục đạt")


if __name__ == "__main__":
    main()
