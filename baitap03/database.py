from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Cấu hình kết nối đến cơ sở dữ liệu MySQL
# Thay thế 'user', 'password', 'host', 'dbname' bằng thông tin thực tế của bạn
SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://user:password@host/dbname"

# Khởi tạo SQLAlchemy Engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Tạo một SessionLocal class
# Phiên bản của cơ sở dữ liệu sẽ được tạo bởi mỗi yêu cầu
# autocommit=False đảm bảo rằng các thay đổi không tự động được commit
# autoflush=False tắt tính năng tự động flush các thay đổi vào DB trước khi query
# bind=engine liên kết session với engine đã tạo
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class cho các model khai báo
# Tất cả các model SQLAlchemy sẽ kế thừa từ lớp này
class Base(DeclarativeBase):
    pass

# Dependency để lấy DB session cho FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
