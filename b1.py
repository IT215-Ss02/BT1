# # (1) Phân tích lỗi

# Khi Client (Frontend) gửi yêu cầu **GET /getStudents**, luồng xử lý diễn ra như sau:

# **Frontend → HTTP Request → Uvicorn → FastAPI Routing → Hàm get_students() → FastAPI Response → Frontend**

# Cụ thể:

# * Frontend gửi HTTP Request đến endpoint **/getStudents**.
# * Uvicorn nhận Request và chuyển cho FastAPI.
# * FastAPI sử dụng Routing để tìm endpoint được khai báo bằng `@app.get("/getStudents")`.
# * FastAPI gọi hàm `get_students()`.
# * Hàm thực hiện câu lệnh:

# ```python
# return "Danh sach sinh vien: " + str(students)
# ```

# * FastAPI trả kết quả về cho Client.

# API vẫn hoạt động bình thường nhưng dữ liệu trả về không đúng định dạng mà Frontend mong muốn.

# Nguyên nhân là do biến `students` ban đầu là một List Python:

# ```python
# ["An", "Binh", "Cuong"]
# ```

# Nhưng khi sử dụng:

# ```python
# str(students)
# ```

# thì List đã bị chuyển thành một **chuỗi (String)**:

# ```text
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
# ```

# Frontend mong muốn nhận một **JSON Array** để có thể duyệt dữ liệu, hiển thị danh sách hoặc xử lý tiếp. Khi Backend trả về String, Frontend chỉ nhận được một chuỗi văn bản nên không thể xử lý như một danh sách dữ liệu.

# Ngoài ra, endpoint hiện tại:

# ```python
# @app.get("/getStudents")
# ```

# không đúng chuẩn **RESTful API**.

# Trong RESTful, URL chỉ nên biểu diễn **tài nguyên (Resource)**, còn hành động đã được xác định bằng HTTP Method.

# Ví dụ:

# * GET /students → Lấy danh sách sinh viên
# * POST /students → Thêm sinh viên
# * PUT /students/1 → Cập nhật sinh viên
# * DELETE /students/1 → Xóa sinh viên

# Do đó không nên đặt URL là **/getStudents**, mà nên đặt là **/students**.

# ---

# # (2) Sửa lỗi

# Code sau khi sửa:

# ```python
from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students
# ```

# Khi Client gửi:

# ```http
# GET /students
# ```

# FastAPI sẽ tự động chuyển List Python thành JSON Array:

# ```json
# [
#     "An",
#     "Binh",
#     "Cuong"
# ]
# ```

# Backend không cần sử dụng `str()` hoặc nối chuỗi (`+`) để trả dữ liệu. FastAPI sẽ tự động chuyển đổi List hoặc Dictionary sang JSON đúng chuẩn để Frontend sử dụng.

# ---

# # Kết luận

# * Luồng xử lý của API là: **Client → HTTP Request → Uvicorn → FastAPI Routing → Hàm xử lý → JSON Response → Client**.
# * Lỗi của chương trình là trả về **String** thay vì **JSON Array**, khiến Frontend không thể xử lý dữ liệu.
# * Endpoint **/getStudents** không đúng chuẩn RESTful vì URL chứa động từ **get**.
# * Endpoint đúng nên là **GET /students**.
# * Chỉ cần `return students`, FastAPI sẽ tự động chuyển đổi dữ liệu sang JSON để Frontend hiển thị.
