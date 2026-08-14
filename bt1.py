import bcrypt


# ==========================================
# 1. Hàm băm mật khẩu
# ==========================================

def hash_password(password: str) -> str:
    # Tạo Salt ngẫu nhiên
    salt = bcrypt.gensalt()

    # Băm password + Salt
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        salt
    )

    # Chuyển bytes thành string
    return hashed_password.decode("utf-8")


# ==========================================
# 2. Hàm kiểm tra mật khẩu
# ==========================================

def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:

    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


# ==========================================
# 3. Kiểm thử
# ==========================================

password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))


# ==========================================
# 4. Kiểm tra cùng một password có hash khác nhau
# ==========================================

hash1 = hash_password("Rikkei@123")
hash2 = hash_password("Rikkei@123")

print("\nHash 1:", hash1)
print("Hash 2:", hash2)
print("Hai hash có giống nhau không?", hash1 == hash2)


# ==========================================
# CÂU HỎI BỔ SUNG
# ==========================================

# 1. Vì sao không nên lưu mật khẩu trực tiếp vào database?
#
# Vì nếu database bị lộ, kẻ tấn công có thể nhìn thấy mật khẩu
# thật của người dùng và sử dụng chúng để đăng nhập.
# Vì vậy phải băm mật khẩu trước khi lưu vào database.


# 2. Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra
#    hai chuỗi hash khác nhau?
#
# Vì mỗi lần bcrypt.gensalt() tạo ra một Salt ngẫu nhiên khác nhau.
# Do đó cùng một password kết hợp với các Salt khác nhau
# sẽ tạo ra các chuỗi hash khác nhau.


# 3. Salt có tác dụng gì trong việc chống Rainbow Table?
#
# Salt làm cho cùng một mật khẩu tạo ra các hash khác nhau.
# Điều này khiến các bảng Rainbow Table được tạo sẵn khó sử dụng
# để dò mật khẩu, vì kẻ tấn công phải tính toán lại hash
# cho từng Salt khác nhau.