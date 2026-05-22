# Câu 2: Vận dụng - Hệ thống đăng nhập bảo mật (4 điểm) 
# Mô phỏng chức năng đăng nhập trước khi vào phần mềm. Giả sử mật khẩu đúng được lưu sẵn trong một biến là 123456.
# 1. Sử dụng vòng lặp để yêu cầu người dùng nhập mật khẩu.
# 2. Nếu nhập đúng, in ra "Đăng nhập thành công!" và kết thúc chương trình.
# 3. Nếu nhập sai, in ra "Mật khẩu sai, vui lòng nhập lại!".
# 4. Ràng buộc: Khách hàng chỉ được phép nhập sai tối đa 3 lần. Nếu quá 3 lần, in ra thông báo "Tài khoản đã bị khóa!" và buộc thoát chương trình.

log_in = 3

while True:
    password_input = input('Nhập mật khẩu: ')

    if password_input == '123456':
        print('Đăng nhập thành công!')
        break
    else:
        log_in -= 1
        print('Mật khẩu sai, vui lòng nhập lại!')
        
        if log_in == 0:
            print('Tài khoản đã bị khóa!')
            break