import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_contact.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# 1. CHUẨN HÓA HỌ TÊN
# =========================
df["full_name"] = (
    df["full_name"]
    .astype("string")
    .str.replace(r"\s+", " ", regex=True)  # xóa khoảng trắng dư
    .str.strip()                           # xóa đầu/cuối
    .str.title()                           # Viết Hoa Mỗi Từ
)

# =========================
# 2. KIỂM TRA EMAIL
# =========================
email_mask = df["email"].astype("string").str.contains(
    r"^[\w\.-]+@[\w\.-]+\.\w+$", regex=True, na=False
)

print("\n=== Email không hợp lệ ===")
print(df.loc[~email_mask, ["student_id", "email"]])

# (tuỳ chọn) gán email sai thành NaN
df.loc[~email_mask, "email"] = pd.NA

# =========================
# 3. CHUẨN HÓA SỐ ĐIỆN THOẠI
# =========================
df["phone"] = (
    df["phone"]
    .astype("string")
    .str.replace(r"\D", "", regex=True)  # chỉ giữ số
)

# =========================
# KẾT QUẢ
# =========================
print("\n=== Dữ liệu sau chuẩn hóa ===")
print(df)

# =========================
# Lưu file
# =========================
df.to_csv("students_contact_cleaned.csv", index=False)

print("\nĐã lưu file students_contact_cleaned.csv")