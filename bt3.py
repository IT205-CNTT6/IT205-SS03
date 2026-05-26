# Input : Là những gì người dùng  sẽ nhập từ bàn phím vào máy tính. 
# Output : 
# TH thành công: Một khung văn bản được căn lề, kẻ dòng đẹp mắt chứa thông tin nhân sự vừa nhập.
# TH thất bại : Một dòng chữ cảnh báo lỗi màu đỏ và không có phiếu nào được in.

# Vòng lặp: Đề bài yêu cầu xử lý đúng 3 nhân viên.
#  Dùng vòng lặp for kết hợp hàm range(1, 4) 
# Công cụ kiểm tra 
# Sử dụng vòng lặp for phụ để quét qua từng ký tự của chuỗi nhập vào. Nếu chuỗi đó chỉ toàn khoảng trắng (hoặc rỗng), ta dùng câu lệnh điều kiện if để chặn lại.
# Công cụ điều hướng: Nếu dữ liệu một người bị lỗi bỏ qua người đó và chuyển sang người tiếp theo
# Dùng lệnh continue để lập tức quay lại đầu vòng lặp for chính, bắt đầu lượt nhập mới.

# Bước 1: Bắt đầu vòng lặp chính (chạy 3 lần, mỗi lần tương ứng với một nhân viên).
# Bước 2: Hiển thị câu hỏi và chờ người dùng nhập vào 3 thông tin: Mã, Tên, Phòng ban.
# Bước 3 (Kiểm tra bẫy): * Xem xét chuỗi Mã và Tên người dùng vừa nhập.Nếu phát hiện Mã hoặc Tên bị rỗng/chỉ toàn dấu cách: In ra màn hình cảnh báo lỗi chữ màu đỏ $\rightarrow$ Chạy lệnh continue để kết thúc sớm lượt này, quay về Bước 1 để nhập người tiếp theo.Ngược lại (Nếu dữ liệu sạch và chuẩn): Chuyển xuống Bước 4.Bước 4: In các đường kẻ trang trí ====== và thông tin nhân viên ra màn hình dưới dạng một tấm phiếu.
# Bước 5: Sau khi vòng lặp chính chạy đủ 3 lần, thoát ra ngoài và in dòng chữ "Hoàn thành chương trình".Khi bạn đã làm rõ ràng




print("=== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ ===")

for i in range(1, 4):
    print(f"--- LƯỢT NHẬP THÔNG TIN CHO NHÂN VIÊN THỨ {i} ---")
    
    ma_nv = input("Nhập Mã nhân viên: ")
    ho_ten = input("Nhập Họ và tên nhân viên: ")
    phong_ban = input("Nhập Phòng ban công tác: ")
    
    
  
    ma_nv_hop_le = False
    ho_ten_hop_le = False
    
    # Kiểm tra Mã nhân viên: Duyệt qua từng ký tự
    for ky_tu in ma_nv:
        if ky_tu != " ":        
            ma_nv_hop_le = True   
            break                 
            
    for ky_tu in ho_ten:
        if ky_tu != " ":         
            ho_ten_hop_le = True 
            break
            
    if ma_nv_hop_le == False or ho_ten_hop_le == False:
        print("\033[91m[CẢNH BÁO] Dữ Liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.\033[0m")
        print("-" * 50 + "\n")
        continue
        
    # Nếu vượt qua kiểm tra -> In phiếu
    print("\n" + "=" * 15 + " PHIẾU HỒ SƠ ĐIỆN TỬ " + "=" * 15)
    print(f" MÃ NHÂN VIÊN  : {ma_nv}")
    print(f" HỌ VÀ TÊN     : {ho_ten}")
    print(f" PHÒNG BAN     : {phong_ban}")
    print("=" * 51)
    print("-" * 50 + "\n")

print("=== HOÀN THÀNH CHƯƠNG TRÌNH ===")