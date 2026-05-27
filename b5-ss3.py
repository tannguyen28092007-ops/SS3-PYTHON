print("===================================================")
print("     KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
print("===================================================")

while True:

    print("\n[Nhập thông tin nhân viên]")

    while True:
        employee_id = input("1. Enter Employee ID: ").strip()

        if employee_id != "":
            break

        print("[!] Lỗi: Employee ID không được để trống!")

    while True:
        employee_name = input("2. Enter Full Name: ").strip()

        if employee_name != "":
            break

        print("[!] Lỗi: Họ tên không được để trống!")

    while True:

        current_salary = float(
            input("3. Enter current Salary in VND (Number > 0): ")
        )

        if current_salary > 0:
            break

        print(
            "[!] Lỗi: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!"
        )

    while True:

        performance_score = float(
            input("4. Enter Performance Score (1.0 to 5.0): ")
        )

        if 1.0 <= performance_score <= 5.0:
            break

        print("[!] Lỗi: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")

    while True:

        experience_years = int(
            input("5. Enter Year of Experience (Integer >= 0): ")
        )

        if experience_years >= 0:
            break

        print("[!] Lỗi: Số năm kinh nghiệm không hợp lệ!")

    print("\n===================================================")
    print("                 E-PROFILE CẬP NHẬT")
    print("===================================================")

    print("- ID:", employee_id)
    print("- Name:", employee_name)
    print("- Salary:", current_salary, "VND")
    print("- KPI Score:", performance_score, "/ 5.0")
    print("- Experience:", experience_years, "years")

    print("===================================================")
    print("                   IT SYSTEM LOG")
    print("===================================================")

    print("employee_id        |", type(employee_id))
    print("employee_name      |", type(employee_name))
    print("current_salary     |", type(current_salary))
    print("performance_score  |", type(performance_score))
    print("experience_years   |", type(experience_years))

    print("---------------------------------------------------")

    continue_choice = input(
        "\nDo you want to enter another employee? (y/n): "
    ).lower()

    if continue_choice == "n":
        break

print("\nSystem shutdown completed.")