# Câu 3: Nâng cao - Thống kê lô hàng nhập (3 điểm) 
# Giả sử thủ kho đang kiểm đếm một lô hàng gồm nhiều thùng. Hãy viết chương trình cho phép thủ kho nhập liên tục số lượng sản phẩm của từng thùng vào hệ thống.
# 1. Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.
# 2. Sử dụng vòng lặp để cho phép người dùng nhập liên tục số lượng của từng thùng.
# 3. Quy tắc xử lý:
#     Nếu nhập vào số âm (< 0): In ra "Số lượng không hợp lệ, bỏ qua thùng này!" (Không cộng dồn).
#     Nếu nhập vào số 0: Chương trình hiểu là đã kiểm đếm xong và kết thúc quá trình nhập (Sử dụng lệnh break).
#     Nếu nhập vào số dương (> 0): Cộng dồn số lượng sản phẩm và tăng biến đếm số thùng hàng.
# 4. Khi kết thúc vòng lặp, in ra màn hình:
#     Tổng số thùng hàng hợp lệ đã đếm.
#     Tổng số lượng sản phẩm thu được.

total_product = 0
box_ok = 0

number_box = int(input('Nhập số thùng hàng: '))
if number_box <= 0:
    print('Số thùng hàng không hợp lệ')

for i in range(1, number_box + 1):
    quantity_product = int(input(f'Nhập số sản phẩm trong thùng {i}: '))

    if quantity_product < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue
    elif quantity_product == 0:
        break
    else:
        total_product += quantity_product
        box_ok += 1

print(f'Tổng số thùng hàng hợp lệ đã đếm {box_ok}')
print(f'Tổng số lượng sản phẩm thu được {total_product}')