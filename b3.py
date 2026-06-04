patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

# Hàm phụ trợ 1: Kiểm tra tính hợp lệ của giới tính 
def validate_gender(gender_input):
    gender_clean = gender_input.strip().lower()
    if gender_clean == "nam" or gender_clean == "nu":
        return True
    return False

# Hàm phụ trợ 2: Tìm kiếm vị trí index của bệnh nhân dựa vào Mã BN
def find_patient_index(patient_list, patient_id):
    id_clean = patient_id.strip().upper()
    for index, p in enumerate(patient_list):
        if p[0] == id_clean:
            return index  # Trả về vị trí nếu tìm thấy
    return -1  # Trả về -1 nếu không tồn tại

# Chức năng 1: Hiển thị danh sách bệnh nhân
def display_patients(patient_list):
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for index, p in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {p[0]} | Tên: {p[1]:<15} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")
    print("-" * 45)

# Chức năng 2: Tiếp nhận bệnh nhân mới
def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    # Vòng lặp nhập và validate Mã bệnh nhân 
    while True:
        patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
        if patient_id == "":
            print("Mã bệnh nhân không được để trống!")
            continue
            
        # Dùng hàm phụ trợ để kiểm tra trùng mã
        if find_patient_index(patient_list, patient_id) != -1:
            print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
            continue
        else:
            break

    # Vòng lặp nhập và validate Tên bệnh nhân 
    while True:
        name = input("Nhập tên bệnh nhân: ").strip().title()
        if name == "":
            print("Tên bệnh nhân không được để trống!") 
            continue
        else:
            break

    # Vòng lặp nhập và validate Giới tính
    while True:
        gender_raw = input("Nhập giới tính Nam/Nữ: ")
        if validate_gender(gender_raw) == False:
            print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
            continue
        else:
            # Chuẩn hóa lại giới tính chữ hoa đầu
            gender = gender_raw.strip().title()
            break

    # Vòng lặp nhập và validate Chẩn đoán bệnh
    while True:
        diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
        if diagnosis == "":
            print("Chẩn đoán bệnh không được để trống!")
            continue
        else:
            break

    # Tạo mảng con chứa thông tin bệnh nhân mới và append vào list lớn
    new_patient = [patient_id, name, gender, diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

# Chức năng 3: Cập nhật chẩn đoán bệnh theo mã BN
def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    ma = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    if ma == "":
        print("Mã bệnh nhân không được để trống!")
        return

    # Tìm vị trí của bệnh nhân
    flag_index = find_patient_index(patient_list, ma)
    
    if flag_index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {ma}!")
    else:
        patient_info = patient_list[flag_index]
        print(f"Tìm thấy bệnh nhân: {patient_info[1]}")
        print(f"Chẩn đoán hiện tại: {patient_info[3]}")
        
        # Vòng lặp chẩn đoán mới không được rỗng
        while True:
            new_diag = input("Nhập chẩn đoán mới: ").strip().capitalize()
            if new_diag == "":
                print("Chẩn đoán bệnh không được để trống!")
                continue
            else:
                # Cập nhật trực tiếp vào vị trí index 3 của mảng con
                patient_info[3] = new_diag
                print("Cập nhật chẩn đoán bệnh thành công!")
                break

# Chức năng 4: Tìm kiếm và thống kê theo tên bệnh
def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    print("Kết quả tìm kiếm:")
    count = 0
    
    for p in patient_list:
        # Chuyển cả hai chuỗi về chữ thường bằng lower để so sánh không phân biệt hoa thường
        if keyword.lower() in p[3].lower():
            count += 1
            print(f"{count}. Mã: {p[0]} | Tên: {p[1]:<15} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")
            
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

if __name__ == '__main__':
    while True:
        print("""
        ===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
        1. Hiển thị danh sách bệnh nhân
        2. Tiếp nhận bệnh nhân mới
        3. Cập nhật chẩn đoán bệnh theo mã BN
        4. Tìm kiếm và thống kê theo tên bệnh
        5. Thoát chương trình
        ===========================================
        """)

        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        # Kiểm tra nếu nhập chữ
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        choice = int(choice)
        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case 1:
                display_patients(patients)
            case 2:
                add_patient(patients)
            case 3:
                update_diagnosis(patients)
            case 4:
                search_by_disease(patients)