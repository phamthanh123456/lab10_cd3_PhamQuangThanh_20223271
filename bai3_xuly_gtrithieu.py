import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_missing.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# XỬ LÝ GIÁ TRỊ THIẾU
# =========================

# 1. gender -> điền "Không rõ"
df["gender"] = df["gender"].fillna("Không rõ")

# 2. attendance_rate -> điền median
median_value = df["attendance_rate"].median()
df["attendance_rate"] = df["attendance_rate"].fillna(median_value)

# 3. phone -> điền "Chưa cập nhật"
df["phone"] = df["phone"].fillna("Chưa cập nhật")

# =========================
# Kết quả sau xử lý
# =========================
print("\n=== Dữ liệu sau khi xử lý thiếu ===")
print(df)

# =========================
# Kiểm tra lại còn thiếu không
# =========================
print("\nSố giá trị thiếu còn lại:")
print(df.isnull().sum())

# =========================
# Lưu file mới
# =========================
df.to_csv("students_filled.csv", index=False)

print("\nĐã lưu file students_filled.csv")