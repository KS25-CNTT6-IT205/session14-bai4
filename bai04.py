# (1) Phân tích và thiết kế giải pháp

# Hàm phụ trợ: calculate_average(student)
# Input: student (dictionary chứa điểm math, physics, chemistry)
# Output: float (điểm trung bình)
# Pseudocode: lấy 3 điểm, tính trung bình, trả về kết quả.

# Hàm display_grades(records)
# Input: records (list các dictionary)
# Output: None (in ra bảng điểm)
# Pseudocode:
# - Nếu records rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
# - Duyệt từng student, gọi calculate_average để tính ĐTB.
# - Dựa vào ĐTB phân loại học lực (Giỏi/Khá/Trung bình/Yếu).
# - In ra bảng điểm theo format.

# Hàm update_student_score(records)
# Input: records (list các dictionary)
# Output: None (cập nhật điểm trong records)
# Pseudocode:
# - Nhập mã sinh viên, chuẩn hóa (strip, upper).
# - Tìm student bằng vòng lặp.
# - Nếu không thấy → báo lỗi.
# - Nếu thấy → hỏi môn (1-Toán, 2-Lý, 3-Hóa).
# - Nhập điểm mới, kiểm tra hợp lệ (0–10, là số).
# - Nếu hợp lệ → cập nhật, in thông báo.

# Hàm generate_report(records)
# Input: records (list các dictionary)
# Output: None (in báo cáo)
# Pseudocode:
# - Nếu records rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
# - Duyệt records, tính ĐTB từng student.
# - Đếm số qua môn (ĐTB >= 5.0), số trượt (ĐTB < 5.0).
# - Tính tỷ lệ %, in báo cáo.

# Hàm find_valedictorian(records)c
# Input: records (list các dictionary)
# Output: None (in thông tin thủ khoa)
# Pseudocode:
# - Nếu records rỗng → in "Hệ thống chưa có dữ liệu sinh viên."
# - Duyệt records, tính ĐTB từng student.
# - Tìm student có ĐTB cao nhất.
# - In thông tin vinh danh.

# Lý do tách hàm: code rõ ràng, dễ bảo trì, dễ kiểm thử, tránh spaghetti code.

# (2) Triển khai code

student_records = [
    {"student_id": "SV001", "name": "Nguyễn Văn A", "math": 8.5, "physics": 7.0, "chemistry": 9.0},
    {"student_id": "SV002", "name": "Trần Thị B", "math": 4.0, "physics": 5.5, "chemistry": 5.0},
    {"student_id": "SV003", "name": "Lê Văn C", "math": 9.5, "physics": 9.0, "chemistry": 8.5}
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, st in enumerate(records, start=1):
        avg = calculate_average(st)
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{i}. [{st['student_id']}] {st['name']} | Toán: {st['math']} | Lý: {st['physics']} | Hóa: {st['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    student = None
    for st in records:
        if st["student_id"] == student_id:
            student = st
            break
    if student is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return
    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa):")
    choice = input("Nhập lựa chọn: ")
    if choice not in ["1", "2", "3"]:
        print("Lựa chọn không hợp lệ!")
        return
    subject_map = {"1": "math", "2": "physics", "3": "chemistry"}
    subject_name = {"1": "Toán", "2": "Lý", "3": "Hóa"}
    new_score_input = input("Nhập điểm mới: ")
    if new_score_input.replace('.', '', 1).isdigit():
        new_score = float(new_score_input)
        if 0 <= new_score <= 10:
            student[subject_map[choice]] = new_score
            print(f">> Đã cập nhật điểm {subject_name[choice]} của sinh viên '{student['name']}' thành {new_score}.")
        else:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
    else:
        print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total = len(records)
    passed = sum(1 for st in records if calculate_average(st) >= 5.0)
    failed = total - passed
    pass_rate = (passed / total) * 100
    fail_rate = (failed / total) * 100
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {fail_rate:.2f}%)")
    print("----------------------")

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    best_student = max(records, key=calculate_average)
    best_avg = calculate_average(best_student)
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {best_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades(student_records)
        case "2":
            update_student_score(student_records)
        case "3":
            generate_report(student_records)
        case "4":
            find_valedictorian(student_records)
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
