from fastapi import FastAPI

app = FastAPI(title="Library API - Bài thực hành 2")

# 1. Cập nhật dữ liệu mẫu: Thêm trường is_available
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Le Minh Huyen",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Le Anh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    }
]

# API 1: Lấy danh sách sách CÓ THỂ mượn (is_available == True)
# -> Áp dụng Cách 2: Dùng List Comprehension (Ngắn gọn, chuẩn phong cách Python)
@app.get("/books/available")
def get_available_books():
    # Cú pháp: [phần_tử for phần_tử trong mảng if điều_kiện]
    available_books = [book for book in books if book["is_available"] == True]
    return available_books


# API 2: Lấy danh sách sách ĐANG ĐƯỢC mượn (is_available == False)
# -> Áp dụng Cách 1: Dùng vòng lặp For truyền thống (Dễ hiểu logic từng bước)
@app.get("/books/borrowed")
def get_borrowed_books():
    borrowed_books = []           # Bước 1: Tạo một danh sách kết quả rỗng
    for book in books:            # Bước 2: Duyệt qua từng cuốn sách trong mảng gốc
        if book["is_available"] == False:  # Bước 3: Kiểm tra trạng thái
            borrowed_books.append(book)    # Bước 4: Nếu thỏa mãn, đưa vào danh sách kết quả
            
    return borrowed_books         # Bước 5: Trả về kết quả
