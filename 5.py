"""
điền id str
điền tên str
điền số tiền đkien phải >0 dùng float
điền điểm kpi   >1.0 và <5.0 dùng float
điền kinh nghiệm làm việc  >0 dùng int

"""
while True : 
    title = "  KIOSK HR: CẬP NHẬP HỒ SƠ & ĐÁNH GIÁ KPI  "
    print("=" *len(title))
    print(title)
    print("=" *len(title))
    print("")
    print("[Nhập thông tin nhân viên]")
    id = str(input("1. Enter Employee ID : "))
    fullname = str(input("2. Enter Full Name: "))

    while True :
        salary = float(input("3. Enter current Salary in VND (Number > 0) :"))
        if salary < 0 : 
            print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        else : 
            break

    while True : 
        performance = float(input("4. Enter Performance Score (1.0 to 5.0): "))
        if performance <1.0 or performance >5.0 :
            print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0! ")
        else : 
            break

    while True :
        year = input("5. Enter Year of Experience (Integer >= 0): ")   
        try:
            year = int(year)
            break
        except:
            print("Cần nhập một số nguyên dương")
        
    title1 = "            E-PROFILE CẬP NHẬT               "
    print("=" *len(title))
    print(title1)
    print("=" *len(title))
    print(f" - ID: {id}")
    print(f" - Name: {fullname}")
    print(f" - Salary: {salary}")
    print(f" - KPI Score: {performance} / 5.0")
    print(f" - Experience: {year} years")

    title2 = "              IT SYSTEM LOG               "
    print("="* len(title))
    print(title2)
    print("="* len(title))

    print(f"employee_id         | {type(id)}")
    print(f"employee_name       | {type(fullname)}")
    print(f"curent_salary       | {type(salary)}")
    print(f"performance_score   | {type(performance)}")
    print(f"experience_years    | {type(year)}")
    print("-" * len(title))
    enter = str(input(" Do you want to enter another employee? (y/n): "))
    if enter == "n":
        print(" Đang tắt Kiosk...  Tạm biệt!")
        break

