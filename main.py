"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            algorithm_choice = input("Chọn thuật toán (1-3): ").strip()
            if algorithm_choice not in ("1", "2", "3"):
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue
            algorithm = ALGORITHMS[int(algorithm_choice) - 1]
            result, count = sort_products(products, algorithm)
            for product in result:
                print(f"{product[0]} | {product[1]} | {product[2]} nghìn")

            print(f"Số phép so sánh: {count}")
        elif choice == "2":
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price = input("Giá (nghìn đồng): ")
            try:
                added_code = add_product(products, code, name, price)
                print(f"Đã thêm {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            rows = bench([500, 1000, 2000])
            for n, selection, bubble, insertion in rows:
                print(f"{n} | {selection:.1f} | {bubble:.1f} | {insertion:.1f}")
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()