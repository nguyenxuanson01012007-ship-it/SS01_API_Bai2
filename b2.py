"""
1.Endpoint đang được khai báo là /student.
2.Vì trong code không có route nào khai báo /students. FastAPI chỉ nhận diện đúng đường dẫn đã được định nghĩa, nên khi gọi /students thì hệ thống báo 404.
3.student là danh từ số ít, thường dùng để lấy thông tin của một sinh viên. Trong khi yêu cầu là lấy toàn bộ danh sách sinh viên, nên endpoint phải là số nhiều /students.
4. students[0] chỉ trả về phần tử đầu tiên trong danh sách (một sinh viên). Yêu cầu là trả về toàn bộ danh sách, nên phải trả về students.

API đúng theo yêu cầu khách hàng  GET /students.
"""
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyễn Văn A", "year": 2022},
    {"id": 2, "name": "Trần Thị B", "year": 2021},
    {"id": 3, "name": "Lê Văn C", "year": 2020},
    {"id": 4, "name": "Phạm Thị D", "year": 2023},
    {"id": 5, "name": "Hoàng Văn E", "year": 2022},
]

# Endpoint chuẩn RESTful
@app.get("/students")
def get_students():
    return students