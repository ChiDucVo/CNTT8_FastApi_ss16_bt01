# Hệ thống Quản Lý Khóa Học với FastAPI và SQLAlchemy

## Mô tả
Bài tập này tập trung vào việc thiết kế và triển khai mô hình quan hệ cơ sở dữ liệu cho một hệ thống quản lý đăng ký khóa học, sử dụng SQLAlchemy ORM trong Python và khung API FastAPI. Mục tiêu chính là xử lý mối quan hệ Nhiều-Nhiều (N-N) thông qua bảng trung gian, thiết lập các ràng buộc khóa ngoại (Foreign Key) và cơ chế đồng bộ hai chiều (back_populates) một cách chính xác.

## Phần 1: Báo cáo thiết kế giải pháp mô hình hóa (Database Design)

### 1. Sơ đồ quan hệ thực thể (Entity-Relationship) mô tả
Hệ thống bao gồm ba thực thể chính với các mối quan hệ như sau:

*   **Student** (Sinh viên): Chứa thông tin về sinh viên.
    *   Thuộc tính: `id` (PK), `full_name`, `status`
*   **Course** (Khóa học): Chứa thông tin về các khóa học.
    *   Thuộc tính: `id` (PK), `name`, `max_students`
*   **Enrollment** (Đăng ký): Là bảng trung gian quản lý mối quan hệ giữa Student và Course.
    *   Thuộc tính: `id` (PK), `student_id` (FK), `course_id` (FK), `enrolled_at`

**Mối quan hệ:**

*   **Student và Enrollment:** Một sinh viên có thể có nhiều đăng ký (`Student` 1:N `Enrollment`).
*   **Course và Enrollment:** Một khóa học có thể có nhiều đăng ký (`Course` 1:N `Enrollment`).
*   **Student và Course:** Một sinh viên có thể đăng ký nhiều khóa học, và một khóa học có thể có nhiều sinh viên đăng ký. Đây là mối quan hệ Nhiều-Nhiều (N:N) được giải quyết thông qua bảng trung gian `Enrollment`.

```
+---------+           +------------+           +--------+
| Student | <-------o | Enrollment | o-------> | Course |
+---------+     1 --- N |            | N --- 1 +--------+
| id (PK) |           +------------+
| name    |           | id (PK)    |
| status  |           | student_id |
+---------+           | course_id  |
                      | enrolled_at|
                      +------------+
```

### 2. Vị trí đặt Khóa ngoại (Foreign Key)

Các khóa ngoại `student_id` và `course_id` được đặt trong bảng `Enrollment`.

**Lý do:**
Bảng `Enrollment` đóng vai trò là bảng trung gian để giải quyết mối quan hệ Nhiều-Nhiều giữa `Student` và `Course`. Mỗi bản ghi trong bảng `Enrollment` biểu thị một lần một `Student` cụ thể đăng ký vào một `Course` cụ thể. Do đó, để liên kết các bản ghi `Enrollment` với các `Student` và `Course` tương ứng, cần có:

*   `student_id`: Là Khóa ngoại tham chiếu đến khóa chính (`id`) của bảng `students`.
*   `course_id`: Là Khóa ngoại tham chiếu đến khóa chính (`id`) của bảng `courses`.

Việc đặt khóa ngoại tại bảng `Enrollment` đảm bảo tính toàn vẹn tham chiếu, ngăn chặn việc tạo ra các đăng ký không hợp lệ (ví dụ: đăng ký cho một sinh viên không tồn tại hoặc một khóa học không tồn tại) và cho phép các hệ quản trị cơ sở dữ liệu (DBMS) thực thi các ràng buộc như CASCADE DELETE hoặc RESTRICT.

### 3. Cơ chế đồng bộ của ORM (tham số `back_populates`)

Tham số `back_populates` trong `sqlalchemy.orm.relationship` được sử dụng để thiết lập mối quan hệ hai chiều (bidirectional relationship) giữa các đối tượng ORM. Nó giúp SQLAlchemy biết rằng hai thuộc tính `relationship` đang trỏ đến nhau, duy trì tính nhất quán của dữ liệu trên cả hai phía của mối quan hệ.

**Ví dụ minh họa:**

*   Trong `Student` model, chúng ta có `enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="student")`. Điều này cho biết thuộc tính `enrollments` của `Student` liên kết với thuộc tính `student` của `Enrollment`.
*   Ngược lại, trong `Enrollment` model, chúng ta có `student: Mapped["Student"] = relationship(back_populates="enrollments")`. Điều này xác nhận rằng thuộc tính `student` của `Enrollment` liên kết ngược lại với `enrollments` của `Student`.

**Lợi ích của `back_populates`:**

1.  **Truy cập hai chiều thuận tiện:** Lập trình viên có thể dễ dàng truy cập dữ liệu từ cả hai phía của mối quan hệ. Ví dụ, từ một đối tượng `Student`, có thể lấy danh sách các `Enrollment` liên quan (`a_student.enrollments`), và từ một đối tượng `Enrollment`, có thể truy cập đối tượng `Student` đã đăng ký (`an_enrollment.student`).
2.  **Duy trì tính nhất quán dữ liệu:** Khi một đối tượng được thêm hoặc xóa khỏi một phía của mối quan hệ, `back_populates` giúp SQLAlchemy tự động cập nhật đối tượng ở phía còn lại trong bộ nhớ, đảm bảo rằng trạng thái của các đối tượng luôn đồng bộ.
3.  **Hỗ trợ quan hệ N-N gián tiếp:** Khi thiết lập mối quan hệ N-N thông qua một bảng trung gian (`secondary`), `back_populates` cũng giúp liên kết các thuộc tính `relationship` trên bảng chính (ví dụ: `Student.courses` và `Course.students`) thông qua bảng trung gian, cho phép truy cập trực tiếp danh sách các khóa học của một sinh viên hoặc danh sách các sinh viên của một khóa học mà không cần phải đi qua bảng `Enrollment` tường minh.

## Phần 2: Triển khai Source Code Khung

Dự án được tổ chức theo cấu trúc thư mục yêu cầu:

```
app/
├── database.py
├── models.py
├── schemas.py
└── main.py
```

### Các tính năng đã triển khai:

*   **`app/database.py`**: Cấu hình kết nối cơ sở dữ liệu (Engine, SessionLocal) và Base cho các model SQLAlchemy.
*   **`app/models.py`**: Định nghĩa các SQLAlchemy Model `Student`, `Course`, và `Enrollment` với đầy đủ các thuộc tính, khóa chính, khóa ngoại, và các mối quan hệ (1-N, N-N) sử dụng `relationship`, `secondary`, và `back_populates` theo chuẩn SQLAlchemy 2.0.
*   **`app/schemas.py`**: Khai báo các Pydantic Schema cho các đối tượng Request/Response DTOs, bao gồm cả cấu hình `model_config = ConfigDict(from_attributes=True)` để FastAPI tự động ánh xạ từ các đối tượng ORM.
*   **`app/main.py`**: Khai báo ứng dụng FastAPI và các endpoint theo yêu cầu (`POST /enrollments` và `GET /students/{student_id}/courses`), trả về dữ liệu mẫu (placeholder) tuân thủ đúng định dạng Pydantic Schema mà không thực hiện logic tương tác CSDL thực tế.

### Hướng dẫn chạy chương trình

1.  **Cài đặt các thư viện cần thiết:**
    Mở terminal và chạy lệnh sau để cài đặt FastAPI, Uvicorn, SQLAlchemy và các thư viện hỗ trợ:
    ```bash
    pip install fastapi uvicorn sqlalchemy pydantic mysql-connector-python
    ```

2.  **Chạy ứng dụng FastAPI:**
    Trong thư mục gốc của dự án (cùng cấp với thư mục `app`), chạy lệnh sau:
    ```bash
    uvicorn app.main:app --reload
    ```
    Ứng dụng sẽ chạy trên `http://127.0.0.1:8000`.

3.  **Truy cập API:**
    Mở trình duyệt hoặc một công cụ API client (như Postman, Insomnia) và truy cập vào địa chỉ sau để xem tài liệu Swagger UI tương tác của API:
    `http://127.0.0.1:8000/docs`

    Bạn có thể thử các endpoint sau:

    *   **POST `/enrollments`:** Gửi yêu cầu đăng ký khóa học.
        *   **Request Body (ví dụ):**
            ```json
            {
              "student_id": 1,
              "course_id": 2
            }
            ```
        *   **Phản hồi (ví dụ):** (dữ liệu mẫu)
            ```json
            {
              "id": 5,
              "student_id": 1,
              "course_id": 2,
              "enrolled_at": "2026-07-13T10:30:00"
            }
            ```

    *   **GET `/students/{student_id}/courses`:** Lấy danh sách khóa học của một sinh viên.
        *   **Path Parameter (ví dụ):** `student_id = 1`
        *   **URL:** `http://127.0.0.1:8000/students/1/courses`
        *   **Phản hồi (ví dụ):** (dữ liệu mẫu)
            ```json
            {
              "student_id": 1,
              "full_name": "Nguyễn Văn An",
              "courses": [
                {
                  "id": 2,
                  "name": "FastAPI Basic"
                },
                {
                  "id": 1,
                  "name": "Python Advanced"
                }
              ]
            }
            ```
            (Nếu `student_id` khác 1, sẽ trả về 404 Not Found do không có dữ liệu mẫu.)
