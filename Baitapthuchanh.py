grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def display_grades(book):
    print("--- Bảng điểm học sinh ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-"*60)
    for student in book:
        math_score = student['info'][0]
        english_score = student['info'][1]
        avg_score = (math_score + english_score)/2
        print(f'{student["id"]}  | {student["name"]:<19} | {math_score:<9} | {english_score:<8} | {avg_score}')
    print("-" * 65)
def add_student(book):
    student_id = input("Nhập mã học sinh mới: ")
    for student in book:
        if student["id"] == student_id:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
    name =  input("Nhập tên học sinh mới: ") 
    math_score = float(input("Nhập vào điểm toán: "))
    english_score = float(input("Nhập vào điểm Tiếng Anh: "))
    new_student = {
        'id':student_id,
        'name':name,
        'info':(math_score,english_score)
    }
    book.append(new_student)
    print(f'Đã thêm thành công học sinh {student_id} vào hệ thống')
def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ")
    for student in book:
        if student["id"] == student_id:
            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))
            student["info"] = (new_math, new_english)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return
    print(f"Lỗi: Không tìm thấy học sinh {student_id}!")
def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ")   
    for student in book:
        if student["id"] == student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return           
    print(f"Lỗi: Không tìm thấy học sinh {student_id}!")
while True:
    choice = input('''
    === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
    1. Xem bảng điểm học sinh
    2. Thêm hồ sơ học sinh mới
    3. Cập nhật điểm số
    4. Xóa hồ sơ học sinh
    5. Thoát chương trình
    ================================
    Chọn chức năng (1-5):
    ''')
    match choice:
        case '1':
           display_grades(grade_book)
        case '2':
            add_student(grade_book)
        case '3':
            update_scores(grade_book)
        case '4':
            delete_student(grade_book )
        case '5':
            print("Thoát chương trình")
            break
        case _:
            print("Lỗi! Lựa chọn không hợp lệ, vui lòng chọn lại")
