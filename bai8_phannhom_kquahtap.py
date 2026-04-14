import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students_level.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# PHÂN NHÓM HỌC LỰC
# =========================

bins = [0, 5, 6.5, 8, 10]
labels = ["Yếu", "Trung bình", "Khá", "Giỏi"]

df["level"] = pd.cut(
    df["score_python"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

# =========================
# KẾT QUẢ
# =========================
print("\n=== Kết quả phân nhóm ===")
print(df[["student_id", "score_python", "level"]])

# =========================
# THỐNG KÊ
# =========================
print("\n=== Số lượng theo level ===")
print(df["level"].value_counts())

# =========================
# Lưu file
# =========================
df.to_csv("students_level_grouped.csv", index=False)

print("\nĐã lưu file students_level_grouped.csv")