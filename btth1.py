inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock+=amount
    print(f'Đã thêm thành công {amount} sản phẩm.')
    return inventory_stock

def validate_number(number):
    if number.isdigit():
        return int(number)
    else:
        return False
    

def calculate_final_price(quantity, price):
    total_amount = quantity*price
    discount = 0.1
    sale = 0.0
    if total_amount >= 1000:
        sale = total_amount*discount
    vat = (total_amount-sale)*0.08
    
    final_amount = total_amount-sale + vat
    print("->Hóa đơn chi tiết:")
    print(f'Số lượng: {quantity} | Đơn giá: {price}')
    print(f'Giảm giá: ${sale}')
    print(f'Thuế VAT : ${vat}')
    print(f'• Tổng thanh toán: ${final_amount:.2f}')
    return final_amount
    
    
def process_sale(quantity, final_total):
    global inventory_stock
    global total_revenue
    if quantity <= inventory_stock:
        inventory_stock -= quantity
        total_revenue += final_total
        return True
    
    return False
    

def print_report():
    """
    Hiển thị báo cáo kinh doanh tổng quan của cửa hàng.
    
    Hàm này truy cập và in ra giá trị hiện tại của hai biến toàn cục:
    - inventory_stock: Số lượng sản phẩm còn lại trong kho.
    - total_revenue: Tổng doanh thu tích lũy từ các hóa đơn đã bán.
    
    Parameters: None
    Returns: None
    """
    global inventory_stock
    global total_revenue
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():    
    while True:
        choice = input("""========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):""").strip()
    
        match choice:
            case '1':
                input_quantity = input("Nhập số lượng sản phẩm muốn thêm:")
                quantity = validate_number(input_quantity)
                if quantity is False or quantity <= 0:
                    print("Số nhập vào không hợp lệ!!!")
                    continue

                add_stock(quantity)
                print("Tồn kho hiện tại",inventory_stock)
            case '2':
                input_quantity = input("Nhập số lượng mua:")
                quantity = validate_number(input_quantity)
                if quantity is False or quantity <= 0:
                    print("Số lượng mua hàng không hợp lệ!")
                    continue
                if quantity > inventory_stock:
                    print(f"Không đủ hàng!!! Kho hiện tại chỉ còn {inventory_stock} sản phẩm.")
                    continue

                input_price = input("Nhập đơn giá ($):")
                price = validate_number(input_price)

                if price <=0:
                    print("ĐƠn giá không hợp lệ!")
                    continue

                final_total=calculate_final_price(quantity,price)
                process_sale(quantity,final_total)
                print("Đã bán thành công!")
            case '3':
                print_report()
            case '4':
                print("Thoát chương trình!")
                break

main()

# Biến Toàn cục (Global): inventory_stock, total_revenue.
# Biến Cục bộ (Local):
#   amount, number, quantity, price, final_total (Tham số của các hàm).
#   total, sale, vat, final (Biến tạm tính toán trong hàm hóa đơn).
#   choice, qty (Biến nhận dữ liệu nhập trong hàm main()).