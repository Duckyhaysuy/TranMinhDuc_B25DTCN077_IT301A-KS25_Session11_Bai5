import thanh_toan as tt

MENU = """===== MOMO - HÀNG ĐỢI THANH TOÁN =====
1. Xem hàng đợi
2. Gửi yêu cầu
3. Xử lý yêu cầu
4. Đo ba cách cài hàng đợi
5. Thoát"""


def format_request(request):
    code, phone, amount = request
    return f"{code} | {phone} | {tt.money(amount)}"


def show_queue(queue):
    if not queue.requests:
        print("Hàng đợi trống.")
        return
    for request in queue.requests:
        print(format_request(request))
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def send_request(queue):
    phone = input("Số điện thoại: ").strip()
    amount_text = input("Số tiền: ").strip()
    code, _, amount = tt.add_request(queue, phone, amount_text)
    print(f"Đã nhận {code}: {tt.money(amount)}.")


def process(queue):
    if not queue.requests:  # hàng trống thì không cần hỏi k
        print("Hàng đợi trống.")
        return
    k = tt.check_count(input("Số yêu cầu cần xử lý: ").strip())
    for request in tt.process_requests(queue, k):
        print(f"Đã xử lý: {format_request(request)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def measure():
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n in (20_000, 40_000, 80_000):
        list_ms = tt.time_list(n)
        linked_ms = tt.time_linked_queue(n)
        deque_ms = tt.time_deque(n)
        print(f"{n} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")
    list_bytes, deque_bytes = tt.memory_sizes(80_000)
    print(f"80000 phần tử: list {list_bytes} byte, deque {deque_bytes} byte")


def main():
    queue = tt.make_queue()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_queue(queue)
            elif choice == "2":
                send_request(queue)
            elif choice == "3":
                process(queue)
            elif choice == "4":
                measure()
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lỗi: Vui lòng chọn từ 1 đến 5")
        except ValueError as error:  # dữ liệu nhập sai
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):  # Ctrl+D hoặc Ctrl+C
            print("\nTạm biệt!")
            break
        print()


if __name__ == "__main__":
    main()
