import pandas as pd
import numpy as np

# Đọc dữ liệu
df = pd.read_csv("students_score.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# PHÁT HIỆN GIÁ TRỊ KHÔNG HỢP LỆ
# =========================

invalid_score = ~df["score_python"].between(0, 10)

print("\n=== Các giá trị không hợp lệ ===")
print(df.loc[invalid_score, ["student_id", "score_python"]])

# =========================
# XỬ LÝ GIÁ TRỊ KHÔNG HỢP LỆ
# =========================

# Gán các giá trị sai thành NaN
df.loc[invalid_score, "score_python"] = np.nan

# Điền NaN bằng median
median_score = df["score_python"].median()
df["score_python"] = df["score_python"].fillna(median_score)

# =========================
# KẾT QUẢ
# =========================
print("\n=== Dữ liệu sau khi xử lý ===")
print(df)

# =========================
# KIỂM TRA LẠI
# =========================
print("\nGiá trị nhỏ nhất:", df["score_python"].min())
print("Giá trị lớn nhất:", df["score_python"].max())

# =========================
# Lưu file
# =========================
df.to_csv("students_score_cleaned.csv", index=False)

print("\nĐã lưu file students_score_cleaned.csv")