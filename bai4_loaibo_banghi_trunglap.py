import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_duplicate.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# KIỂM TRA TRÙNG LẶP
# =========================

# 1. Trùng hoàn toàn
print("\nSố dòng trùng hoàn toàn:", df.duplicated().sum())

# 2. Trùng theo student_id
print("Số dòng trùng theo student_id:", df.duplicated(subset=["student_id"]).sum())

# =========================
# XÓA TRÙNG
# =========================

# 1. Xóa trùng hoàn toàn
df = df.drop_duplicates()

# 2. Xóa trùng theo student_id (giữ dòng đầu tiên)
df = df.drop_duplicates(subset=["student_id"], keep="first")

# =========================
# KẾT QUẢ
# =========================
print("\n=== Dữ liệu sau khi xóa trùng ===")
print(df)

# =========================
# Lưu file mới
# =========================
df.to_csv("students_cleaned_no_duplicates.csv", index=False)

print("\nĐã lưu file students_cleaned_no_duplicates.csv")