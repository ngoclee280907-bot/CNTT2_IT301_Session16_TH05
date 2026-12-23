"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code = str(code).strip().upper()
    name = str(name).strip()
    if len(code) != 6 or not code.startswith("DMX") or not code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for product in products:
        if product[0].upper() == code:
            raise ValueError(f"Mã đã có: {code}")
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    price_text = str(price_text).strip()
    if not price_text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price = int(price_text)
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    result = [product[:] for product in products]
    count = 0
    if algorithm == "selection":
        for i in range(len(result) - 1):
            min_index = i
            for j in range(i + 1, len(result)):
                count += 1
                if (result[j][2], result[j][0]) < (result[min_index][2], result[min_index][0]):
                    min_index = j
            if min_index != i:
                result[i], result[min_index] = result[min_index], result[i]
    elif algorithm == "bubble":
        for i in range(len(result) - 1):
            changed = False
            for j in range(len(result) - 1 - i):
                count += 1
                if (result[j][2], result[j][0]) > (result[j + 1][2], result[j + 1][0]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    changed = True
            if not changed:
                break
    else:
        for i in range(1, len(result)):
            current = result[i]
            j = i - 1
            while j >= 0:
                count += 1
                if (result[j][2], result[j][0]) <= (current[2], current[0]):
                    break
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
    return result, count


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    rows = []
    for n in sizes:
        products = [
            [f"DMX{i:03d}", f"San pham {i}", rng.randint(10, 100000)]
            for i in range(n)
        ]
        times = []
        for algorithm in ALGORITHMS:
            def run_sort(data=products, alg=algorithm):
                sort_products(data, alg)
            elapsed = timeit.timeit(run_sort, number=1)
            times.append(elapsed * 1000)
        rows.append((n, *times))
    return rows
