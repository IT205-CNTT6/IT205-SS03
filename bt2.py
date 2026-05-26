

print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT---")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print (" --- Đang xử lý nhân vien số", employee_number, " --- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BÁO: Nhân viên nghi cả tháng. Không xet duyet thưong.")
        continue
    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chúc mung nhan dược", bonus_amount, "VNĐ tien thưởng!")
    print("-----------------------------------------------------------\n")

print ("Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")

# Khi nhập 0 vào vào ta thực hiện tiếp tục trong vòng lặp là đến if sẽ in ra cảnh báo và sẽ không dừng lại
# tiếp tục sử lí đến bước bonus_amount và in ra gửi email về

# Vì code thực hiện trong vòng lặp chạy từ trên xuống dù có if đã in ra cảnh báo
# mà không có gì dừng nó lại thì nó vẫn sẽ tiếp tục chạy những dòng code dưới nó

# vấn đề ở đây là thiếu đi continue/break để xử lí cho việc bỏ qua số ngày công bằng 0 và không thực hiện những bước tiếp theo dưới dòng lệnh cảnh báo.
