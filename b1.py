

print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
total_budget = 0
# Vòng lặp chạy 3 lần để nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

# Khởi tạo chiếc hộp dựng tổng tiền

    print ("Đang xử lý nhân viên số", employee_number)
# Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))

# Thực hiện thao tác cộng don tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print ("= KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUAN BỊ LÀ:", total_budget, "VNĐ")

# vô nó sẽ thực hiện vòng cho người dùng nhập vào lương người thứ 1 cũng khởi tạo total_budget sau đó 
# cộng dồn vào total_budget và tiếp tục đến người thứ 2 mỗi lần sẽ khởi tạo total_budget =0  rồi cộng dồn với lương mới vừa 
# nhập mà không cộng với những người trước đó

# Vì biến total_budget đang nằm trong phần vòng lặp for nên mỗi lặp nó sẽ khởi tạo mỗi biến total_budget = 0 mới mà không giữ lại được lương của lần nhập lương trước

# Lỗi gán biến sai vị trí trong vòng lặp 