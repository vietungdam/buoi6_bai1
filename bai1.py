# Dữ liệu đầu vào
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  " 

# Gán lại giá trị sau khi áp dụng các phương thức xử lý chuỗi
# Kết hợp strip() để xóa khoảng trắng và title()/upper()/lower() để chuẩn hóa định dạng
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

# In kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Khi gọi các phương thức xử lý chuỗi, Python không thay đổi chuỗi gốc mà sẽ tạo ra và trả về một chuỗi mới đã được xử lý. 
# Trong đoạn mã cũ (Legacy code), lập trình viên gọi hàm nhưng không lưu lại kết quả, nên các biến student_name, student_code, 
# và email vẫn giữ nguyên giá trị ban đầu.

# Để kết quả xử lý có hiệu lực, bạn phải gán lại (reassign) chuỗi mới trả về vào chính biến đó (hoặc gán vào một biến mới).