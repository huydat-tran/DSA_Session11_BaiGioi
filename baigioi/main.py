"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""

from cong_thuc import (
    Shop,
    money,
    eval_v1,
    eval_v2,
    set_formula,
    promo_prices,
    benchmark,
)

SIZES = (1000, 2000, 4000)


def show_menu():
    """In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""

    shop = Shop()
    print(f"Công thức: {shop.formula}")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:
                case "1":
                    prices = promo_prices(shop)

                    print(f"Công thức: {shop.formula}")

                    for product_id, name, original_price, promo_price in prices:
                        print(
                            f"{product_id} | {name} | "
                            f"{money(original_price)} -> {money(promo_price)}"
                        )

                case "2":
                    formula = input("Nhập công thức mới: ")

                    set_formula(shop, formula)

                    print(f"Đã áp dụng: {shop.formula}")

                case "3":
                    print("\nChọn giải pháp:")
                    print("1. eval_v1 - Xử lý bằng danh sách")
                    print("2. eval_v2 - Xử lý bằng Stack")

                    solution = input("Lựa chọn (1-2): ").strip()

                    match solution:
                        case "1":
                            evaluator = eval_v1
                        case "2":
                            evaluator = eval_v2
                        case _:
                            print("Lựa chọn không hợp lệ.")
                            continue

                    formula = input("Nhập công thức cần thử: ")
                    price_text = input("Nhập giá gốc: ").strip()

                    if not price_text.isdigit():
                        raise ValueError("Giá phải là số nguyên không âm")

                    price = int(price_text)

                    result = evaluator(formula, price)
                    print(f"Kết quả: {money(result)}")

                case "4":
                    results = benchmark(SIZES)

                    print("\n===== SO SÁNH HIỆU NĂNG =====")
                    print(f"{'Số toán tử':<15}{'eval_v1 (ms)':<18}{'eval_v2 (ms)':<18}")

                    for n, time_v1, time_v2 in results:
                        print(f"{n:<15}{time_v1:<18.3f}{time_v2:<18.3f}")

                case "5":
                    print("Đã lưu công thức. Tạm biệt!")
                    break

                case _:
                    raise ValueError(
                        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                    )

        except ValueError as error:
            print(f"Lỗi: {error}")

        except (EOFError, KeyboardInterrupt):
            print("\nĐã thoát chương trình.")
            break


if __name__ == "__main__":
    main()
