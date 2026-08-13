from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = "your-secret-key-here"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token đã hết hạn")
    except jwt.InvalidTokenError:
        raise Exception("Token không hợp lệ")

if __name__ == "__main__":
    token = create_access_token(
        data={
            "sub": "student01@gmail.com",
            "user_id": 1,
            "role": "student"
        },
        expires_minutes=30
    )

    print(token)
    print(decode_access_token(token))
    
#Ba phần của JWT la Header, Payload và Signature (phân cách bằng dấu chấm .)
#Không. Payload chỉ mã hóa dạng Base64URL để truyền đi, ai cũng có thể đọc được thông tin bên trong
#Vai trò: Xác minh tính nguyên vẹn của Token, đảm bảo Token do đúng Server tạo ra và dữ liệu bên trong không bị sửa đổi
# Chuỗi Signature sẽ không còn khớp nữa. Khi Server gọi hàm decode, hệ thống sẽ phát hiện lỗi và từ chối Token lập tức