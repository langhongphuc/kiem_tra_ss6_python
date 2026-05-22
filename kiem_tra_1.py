# Câu 1: Khởi động - Tính tiền thanh toán (3 điểm) 
# Viết chương trình tính tiền mua hàng cho khách.
# 1. Yêu cầu người dùng nhập vào Đơn giá của một sản phẩm và Số lượng mua.
# 2. Tính Tổng tiền = Đơn giá * Số lượng.
# 3. Áp dụng logic khuyến mãi:
#   Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
#   Nếu Tổng tiền < 1.000.000, không giảm giá.
# 4. In ra màn hình số tiền cuối cùng khách phải thanh toán.

price = int(input('Nhập đơn giá: '))
quantity = int(input('Nhập số lượng mua: '))

if price <= 0 or quantity <= 0:
    print('Dữ liệu không hợp lệ')

total_mmoney = price * quantity

if total_mmoney >= 1000000:
    final_money = total_mmoney * 0.9
else:
    final_money = total_mmoney

print(f'Số tiền phải trả: {final_money}')