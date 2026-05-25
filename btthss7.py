
raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    
    if choice == "1":
        print("Chuỗi dữ liệu gốc:", raw_input)

    
    elif choice == "2":
        
        parts = raw_input.split(";")
        name = parts[0].strip()
        birth_year = parts[1].strip()

        name = name.title()

        age = 2026 - int(birth_year)

        print("\n--- Thông tin sau khi xử lý ---")
        print("Họ tên:", name)
        print("Năm sinh:", birth_year)
        print("Tuổi:", age)

    elif choice == "3":
        parts = raw_input.split(";")
        name = parts[0].strip().title()
        birth_year = parts[1].strip()

        name_parts = name.split()

        ho = name_parts[0]
        ten_dem = name_parts[1]
        ten = name_parts[2]

        email = (ho[0] + ten_dem[0] + ten).lower() + "@company.com"


        id_member = ten.upper() + birth_year[-2:]

    
        print("\n===== THẺ THÀNH VIÊN =====")
        print(f"Họ tên : {name}")
        print(f"Năm sinh: {birth_year}")
        print(f"Email  : {email}")
        print(f"Mã ID  : {id_member}")
        print("==========================")

    
    elif choice == "4":
        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")