# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

# Cộng thêm phí đóng gói
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)

# Giá sản phẩm: 100000
# Giảm giá: 10% = 0.1
# Phí ship: 15000

#Câu 1:
'''
def calculate_final_price(price, discount, shipping_fee):

Python sẽ gán tham số theo thứ tự:

Giá trị truyền vào	Tham số nhận
100000	price
15000	discount
0.1	shipping_fee

Vì vậy:

15000 được gán cho discount
0.1 được gán cho shipping_fee
'''

#Câu 2:
'''
Nguyên nhân là chương trình hiểu 15000 là tỷ lệ giảm giá thay vì phí vận chuyển.
'''

#Câu 3:
'''
Dòng lệnh:

final_payment = order_total + 5000

gây lỗi:

TypeError

vì order_total không phải là số mà là giá trị None.
Python không thể thực hiện phép cộng:
'''

#Câu 4:
'''
Biến:

order_total

đang mang giá trị: None

Vì hàm:

def calculate_final_price(...):

không có câu lệnh return.
Khi một hàm không có return, Python tự động trả về:

None
'''

#Câu 5:
'''
Sự khác nhau giữa print() và return:

print()	                                return
Hiển thị dữ liệu ra màn hình	        Trả kết quả về nơi gọi hàm
Không lưu được để tính toán tiếp	    Có thể lưu vào biến
Chỉ phục vụ việc hiển thị	            Phục vụ xử lý dữ liệu
'''

#Câu 6:
'''
Cần sửa hàm bằng cách:
Truyền tham số đúng thứ tự:
price
discount
shipping_fee
Dùng return total thay cho print()
'''