import sys
import time
from collections import deque

MIN_AMOUNT = 1_000
MAX_AMOUNT = 50_000_000


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None: 
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("Hàng đợi trống")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return node.value

    def is_empty(self):
        return self.size == 0


class PaymentQueue:
    """Hàng đợi yêu cầu thanh toán, lưu bằng deque."""
    def __init__(self):
        self.requests = deque()
        self.next_number = 1  # số thứ tự của mã yêu cầu tiếp theo


def money(amount):
    """150000 -> '150.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def check_phone(phone):
    """Số điện thoại: đúng 10 chữ số, bắt đầu bằng 0."""
    is_digits = phone.isascii() and phone.isdigit()
    if not (is_digits and len(phone) == 10 and phone[0] == "0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def check_amount(text):
    """Đổi chuỗi thành số tiền hợp lệ."""
    error = "Số tiền phải là số nguyên từ 1.000 đến 50.000.000"
    # Giới hạn độ dài để chuỗi số quá dài không làm int() báo lỗi khác
    if not (text.isascii() and text.isdigit() and len(text) <= 20):
        raise ValueError(error)
    amount = int(text)
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError(error)
    return amount


def check_count(text):
    """Đổi chuỗi k thành số nguyên dương."""
    error = "k phải là số nguyên dương"
    if not (text.isascii() and text.isdigit() and len(text) <= 20):
        raise ValueError(error)
    count = int(text)
    if count == 0:
        raise ValueError(error)
    return count


def add_request(queue, phone, amount_text):
    phone = check_phone(phone)
    amount = check_amount(amount_text)
    code = f"YC{queue.next_number:05d}"
    request = (code, phone, amount)
    queue.requests.append(request)
    queue.next_number += 1
    return request


def process_requests(queue, k):
    """Lấy tối đa k yêu cầu ở đầu hàng, đúng thứ tự gửi."""
    processed = []
    while k > 0 and queue.requests:
        processed.append(queue.requests.popleft())
        k -= 1
    return processed


def make_queue():
    """Hàng đợi mẫu có 4 yêu cầu."""
    queue = PaymentQueue()
    add_request(queue, "0901112223", "150000")
    add_request(queue, "0934556677", "2500000")
    add_request(queue, "0987001122", "45000")
    add_request(queue, "0909090909", "800000")
    return queue


def time_list(n):
    items = list(range(n))
    start = time.perf_counter()
    while items:
        items.pop(0)
    return (time.perf_counter() - start) * 1000


def time_linked_queue(n):
    items = LinkedQueue()
    for i in range(n):
        items.enqueue(i)
    start = time.perf_counter()
    while not items.is_empty():
        items.dequeue()
    return (time.perf_counter() - start) * 1000


def time_deque(n):
    items = deque(range(n))
    start = time.perf_counter()
    while items:
        items.popleft()
    return (time.perf_counter() - start) * 1000


def memory_sizes(n):
    return sys.getsizeof(list(range(n))), sys.getsizeof(deque(range(n)))
