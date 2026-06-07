student_profile = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17, 
        "xep_loai": "Giỏi" 
    }
]

def tinh_diem_va_xep_loai(toan, ly, hoa):
    avg_score = round((toan + ly + hoa) / 3, 2)
    if avg_score < 5.0:
        title = "Yếu"
    elif avg_score < 7.0:
        title = "Trung bình"
    elif avg_score < 8.0:
        title = "Khá"
    else:
        title = "Giỏi"
    return avg_score, title

def hien_thi(profile):
    if len(profile) == 0:
        print("Danh sách đang trống, không có thông tin sinh viên!")
    else:
        print(f"{'STT':<5} | {'Mã SV':<8} | {'Họ và tên':<18} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'Điểm TB':<7} | {'Xếp loại'}")
        print("-" * 75)
        for i, student in enumerate(profile):
            print(f"{i+1:<5} | {student['id']:<8} | {student['ten']:<18} | {student['diem_toan']:<5} | {student['diem_ly']:<5} | {student['diem_hoa']:<5} | {student['diem_tb']:<7} | {student['xep_loai']}")

def them_sv(profile):
    while True:
        inp_id = input("Nhập mã sinh viên mới (hoặc nhấn Enter để hủy): ").strip().upper()
        if not inp_id:
            return
        
        found = any(student['id'] == inp_id for student in profile)
        if found:
            print("Sinh viên đã tồn tại! Vui lòng nhập mã khác.")
            continue
        
        ten = input("Nhập họ và tên: ").strip()
        try:
            diem_toan = float(input("Nhập điểm Toán (0-10): "))
            diem_ly = float(input("Nhập điểm Lý (0-10): "))
            diem_hoa = float(input("Nhập điểm Hóa (0-10): "))
            
            if not (0 <= diem_toan <= 10 and 0 <= diem_ly <= 10 and 0 <= diem_hoa <= 10):
                print("Điểm số phải nằm trong khoảng từ 0 đến 10! Vui lòng làm lại.")
                continue
        except ValueError:
            print("Điểm số phải là một số! Vui lòng làm lại.")
            continue
            
        dtb, xl = tinh_diem_va_xep_loai(diem_toan, diem_ly, diem_hoa)
        
        new_student = {
            "id": inp_id,
            "ten": ten,
            "diem_toan": diem_toan,
            "diem_ly": diem_ly,
            "diem_hoa": diem_hoa,
            "diem_tb": dtb,
            "xep_loai": xl
        }
        profile.append(new_student)
        print("Thêm sinh viên mới thành công!")
        break

def cap_nhat_sv(profile):
    inp_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    for student in profile:
        if student['id'] == inp_id:
            print(f"Tìm thấy sinh viên: {student['ten']}")
            student['ten'] = input(f"Nhập tên mới (Bỏ trống nếu giữ nguyên '{student['ten']}'): ").strip() or student['ten']
            
            try:
                toan_str = input(f"Điểm Toán mới (Bỏ trống nếu giữ nguyên {student['diem_toan']}): ").strip()
                student['diem_toan'] = float(toan_str) if toan_str else student['diem_toan']
                
                ly_str = input(f"Điểm Lý mới (Bỏ trống nếu giữ nguyên {student['diem_ly']}): ").strip()
                student['diem_ly'] = float(ly_str) if ly_str else student['diem_ly']
                
                hoa_str = input(f"Điểm Hóa mới (Bỏ trống nếu giữ nguyên {student['diem_hoa']}): ").strip()
                student['diem_hoa'] = float(hoa_str) if hoa_str else student['diem_hoa']
                
                student['diem_tb'], student['xep_loai'] = tinh_diem_va_xep_loai(student['diem_toan'], student['diem_ly'], student['diem_hoa'])
                print("Cập nhật thông tin thành công!")
            except ValueError:
                print("Điểm số không hợp lệ. Hủy cập nhật điểm!")
            return
    print("Không tìm thấy mã sinh viên này.")

def xoa_sv(profile):
    inp_id = input("Nhập mã sinh viên muốn xóa: ").strip().upper()
    for student in profile:
        if student['id'] == inp_id:
            profile.remove(student)
            print(f"Đã xóa sinh viên có mã {inp_id} thành công.")
            return
    print("Không tìm thấy mã sinh viên cần xóa.")

def tim_kiem_sv(profile):
    keyword = input("Nhập mã sinh viên hoặc tên cần tìm: ").strip().lower()
    results = [s for s in profile if keyword in s['id'].lower() or keyword in s['ten'].lower()]
    if results:
        print(f"\nTìm thấy {len(results)} kết quả trùng khớp:")
        hien_thi(results)
    else:
        print("Không tìm thấy sinh viên nào phù hợp.")

def sap_xep_sv(profile):
    profile.sort(key=lambda x: x['diem_tb'], reverse=True)
    print("Đã sắp xếp danh sách sinh viên theo Điểm TB giảm dần!")
    hien_thi(profile)

def thong_ke_diem(profile):
    if not profile:
        print("Không có dữ liệu để thống kê.")
        return
    tong_diem = sum(s['diem_tb'] for s in profile)
    dtb_lop = round(tong_diem / len(profile), 2)
    print(f"Số lượng sinh viên: {len(profile)}")
    print(f"Điểm trung bình của toàn bộ danh sách lớp: {dtb_lop}")

def max_min_diem_tb(profile):
    if not profile:
        print("Không có dữ liệu.")
        return
    max_dtb = max(s['diem_tb'] for s in profile)
    min_dtb = min(s['diem_tb'] for s in profile)
    
    print(f"\nSinh viên có điểm TB CAO NHẤT ({max_dtb}):")
    hien_thi([s for s in profile if s['diem_tb'] == max_dtb])
    
    print(f"\nSinh viên có điểm TB THẤP NHẤT ({min_dtb}):")
    hien_thi([s for s in profile if s['diem_tb'] == min_dtb])

def thong_ke_hoc_luc(profile):
    stats = {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 0}
    for s in profile:
        stats[s['xep_loai']] = stats.get(s['xep_loai'], 0) + 1
        
    print("\nBẢNG PHÂN LOẠI HỌC LỰC:")
    for loai, so_luong in stats.items():
        print(f" - Học lực {loai}: {so_luong} sinh viên")

def main():
    while True:
        choice = input("""
================ MENU CHỨC NĂNG ================
1. Hiển thị danh sách sinh viên						
2. Thêm mới sinh viên							
3. Cập nhật thông tin sinh viên						
4. Xoá sinh viên								
5. Tìm kiếm sinh viên							
6. Sắp xếp danh sách sinh viên						
7. Thống kê điểm TB							
8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất			
9. Phân loại học lực sinh viên						
10. Thoát
=================================================
Nhập lựa chọn 1-10: """)
        
        print("\n" + "="*40)
        match choice:
            case '1':
                hien_thi(student_profile)
            case '2':
                them_sv(student_profile)
            case '3':
                cap_nhat_sv(student_profile)
            case '4':
                xoa_sv(student_profile)
            case '5':
                tim_kiem_sv(student_profile)
            case '6':
                sap_xep_sv(student_profile)
            case '7':
                thong_ke_diem(student_profile)
            case '8':
                max_min_diem_tb(student_profile)
            case '9':
                thong_ke_hoc_luc(student_profile)
            case '10':
                print("Thoát chương trình thành công. Tạm biệt!!!")
                break
            case _:
                print("Vui lòng nhập đúng lựa chọn từ 1 đến 10.")
        print("="*40)

if __name__ == "__main__":
    main()