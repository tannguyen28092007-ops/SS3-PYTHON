print("===== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ =====")

for employee_number in range(1, 4):

    print("\nNhập thông tin nhân viên thứ", employee_number)

    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id.strip() == "" or full_name.strip() == "":

        print("\nCẢNH BÁO! dữ liệu hoặc tên không hợp lệ hủy bỏ tạo hồ sơ cho nhân viên này")
        continue

    print("\n========== HỒ SƠ NHÂN SỰ ==========")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", full_name)
    print("Phòng ban    :", department)
    print("===================================")

print("\nĐã hoàn tất onboarding cho 3 nhân viên mới!")