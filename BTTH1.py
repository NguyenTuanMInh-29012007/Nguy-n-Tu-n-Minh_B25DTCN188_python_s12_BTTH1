cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]


while True:
    choice = input(f"""
        {"="*50}
                  SHOPEE CART MANAGEMENT SYSTEM
        {"="*50}
        1. Xem chi tiết giỏ hàng & Tính tổng tiền
        2. Thêm sản phẩm mới / Cộng dồn số lượng
        3. Cập  nhật số lượng của một sản phẩm
        4. Xóa sản phẩm khỏi giỏ hàng
        5. Thoát chương trình
        {"="*50}
        Mời bạn chọn chức năng (1-5) : """)

    if not choice.isdigit():
        print("Lựa chọn phải nhập đúng dạng số!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            total_price = 0
            quantity = 0

            print("\n---- CHI TIẾT GIỎ HÀNG ----")
            print(f"{"STT":<3} | {"Mã SP":^5} | {'Tên Sản Phẩm':<20} | {"SL":^3}| {"Đơn Giá":<15}| {"Thành Tiền":^5}")
            print("-"*80)
            for index, value in enumerate(cart_items, start=1):
                quantity += value['number']
                final_price = value['number'] * value['price']
                total_price += final_price
                print(f"{index:<3} | {value['id']:^5} | {value['name']:<20} |{value['number']:<3}| {value['price']:<13,}đ | {final_price:<5,}đ")

            
            print("-"*80)

            print("=> Tổng số lượng sản phẩm trong giỏ: ", quantity)
            print(f"=> TỔNG TIỀN THANH TOÁN {total_price:,}đ")
        case 2:
            product_id = input("Nhập MÃ sản phẩm: ").strip().upper()
            product_name = input("Nhập Tên sản phẩm: ").strip()
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập giá: "))

            if quantity <= 0 or price < 0:
                print("Giá hoặc số lượng nhập không hợp lệ! (<=0)")
                continue

            found = False

            for value in cart_items:
                if value['id'] == product_id:
                    print("Mã sản phẩm này đã tồn tại! Nên được cộng thêm số lượng theo bạn nhập")
                    value['number'] += quantity
                    found = True
                    break
            
            if found == False:
                item = {
                    "id": product_id,
                    "name": product_name, 
                    "number": quantity, 
                    "price": price
                }
                cart_items.append(item)
                print("Thêm Thành Công sản phẩm mới!")
                    
        case 3:
            product_id = input("Nhập MÃ sản phẩm cần cập nhật:").strip().upper()

            found = False 

            for product in cart_items:
                if product['id'] == product_id:
                    found = True
                    new_quantity = int(input(f"Nhập số lượng sản phẩm {product['name']} cần thay đổi ({product['number']}): "))

                    while new_quantity <= 0:
                        new_quantity = int(input("Số lượng nhập không hợp lệ! Vui lòng nhập (>0): "))

                    product['number'] = new_quantity
                    print("Cập nhật số lượng thành công!")

                    break

            if found == False:
                print("Không tìm thấy MÃ bạn vừa nhập!")

        case 4:
            product_id = input("Nhập MÃ sản phẩm cần Xóa:").strip().upper()

            found = False 

            for product in cart_items:
                if product['id'] == product_id:
                    found = True
                    
                    cart_items.remove(product)
                    print(f"Xóa thành công {product['name']}")
                    break

            if found == False:
                print("Không tìm thấy MÃ bạn vừa nhập!")

        case 5:
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập (1-5): ")