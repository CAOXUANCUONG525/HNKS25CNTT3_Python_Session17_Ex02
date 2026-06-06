product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

dict_products = []
def translate_data(product_list, dict_product):
    data_parts = [raw.split("-") for raw in product_list]
    for item in data_parts:
        item_product = {
            "id": item[0],
            "name": item[1],
            "price": int(item[2]),
            "rating": float(item[3])
        }
        dict_products.append(item_product)
    return dict_products

template = "Mã: {id:<20} | Tên: {name:<20} | Giá: {price:,} VNĐ | Đánh giá: {rating}"
def translate(products):
# products = translate_data(product_list)
    print("--- DANH SÁCH TEM NHÃN ---")
    for product in products:
        print(template.format_map(product))

def sort_list(dict_products):
    dict_products.sort(key=lambda x: (-x['rating'], x['price']))
    print("--- DANH SÁCH SẢN PHẨM ĐÃ SẮP XẾP ---")
    for product in dict_products:
        print(template.format_map(product))

def total_price(dict_products):
    from functools import reduce
    total = reduce(lambda acc, x: acc + x['price'], dict_products, 0)
    print(f"Tổng giá trị kho hàng: {total:,} VNĐ")
    return total

def close_system():
    print("Đang đóng hệ thống...")
    exit()



def main():
    while True:
        try:
            choice = int(input('''
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4):
'''))
            if choice <= 0 or choice > 4:
                print("Vui lòng chọn đúng menu!")

            match choice:
                case 1:
                    products = translate_data(product_list, dict_products)
                    translate(products)
                case 2:
                    sort_list(dict_products)
                case 3:
                    print("--- TỔNG GIÁ TRỊ KHO ---")
                    bill = total_price(dict_products)
                    print(f"Tổng giá trị các mặt hàng hiện tại: {bill:,} VNĐ")

                case 4:
                    close_system()


        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu.")
main()