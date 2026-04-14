import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_attendance.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# TÍNH IQR
# =========================
q1 = df["attendance_rate"].quantile(0.25)
q3 = df["attendance_rate"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

print("\nQ1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Ngưỡng dưới:", lower)
print("Ngưỡng trên:", upper)

# =========================
# LỌC OUTLIER
# =========================
outlier_df = df[
    (df["attendance_rate"] < lower) |
    (df["attendance_rate"] > upper)
]

print("\n=== Các bản ghi nghi ngờ (outlier) ===")
print(outlier_df[["student_id", "attendance_rate"]])

# =========================
# LƯU DANH SÁCH NGHI NGỜ
# =========================
outlier_df.to_csv("attendance_outliers.csv", index=False)

print("\nĐã lưu file attendance_outliers.csv")

# =========================
# (TUỲ CHỌN) ĐÁNH DẤU TRONG DATA GỐC
# =========================
df["is_outlier"] = (
    (df["attendance_rate"] < lower) |
    (df["attendance_rate"] > upper)
)

print("\n=== Dữ liệu có đánh dấu outlier ===")
print(df)

# Lưu file full
df.to_csv("students_attendance_checked.csv", index=False)

print("\nĐã lưu file students_attendance_checked.csv")