import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_birthdate.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# CHUYỂN SANG DATETIME
# =========================
df["birth_date"] = pd.to_datetime(
    df["birth_date"],
    errors="coerce",   # lỗi -> NaT
    dayfirst=True      # định dạng ngày/tháng/năm
)

# =========================
# KIỂM TRA GIÁ TRỊ LỖI
# =========================
print("\nSố giá trị không chuyển đổi được:", df["birth_date"].isna().sum())

print("\n=== Các dòng lỗi ===")
print(df[df["birth_date"].isna()])

# =========================
# (TUỲ CHỌN) XỬ LÝ LỖI
# =========================
# Ví dụ: điền ngày mặc định
# df["birth_date"] = df["birth_date"].fillna(pd.Timestamp("2000-01-01"))

# =========================
# KẾT QUẢ
# =========================
print("\n=== Dữ liệu sau chuyển đổi ===")
print(df)

# =========================
# Lưu file
# =========================
df.to_csv("students_birthdate_cleaned.csv", index=False)

print("\nĐã lưu file students_birthdate_cleaned.csv")