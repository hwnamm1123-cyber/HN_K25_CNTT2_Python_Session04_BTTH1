print("--- HỆ THỐNG ---")

# chức năng 1
total_price = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# chức năng 2 giảm gá
if total_price >= 500000:
    # giảm 10%
    discount = total_price * 0.1
else:
    # k giảm
    discount = 0

# chưuc năg 3 thống kê
final_total = total_price - discount

# hiển thị
print("---- HÓA ĐƠN THANH TOÁN RIKKEI STORE ----")
print(f"Số tiền được giảm giá: {discount:.0f} VND")
print(f"Tổng tiền khách phải trả: {final_total:.0f} VND")