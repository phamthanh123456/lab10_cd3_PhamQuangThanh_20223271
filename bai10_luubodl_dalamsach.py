import pandas as pd
import numpy as np

# =========================
# ĐỌC DỮ LIỆU
# =========================
df = pd.read_csv("student_performance_raw.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# CHUẨN HÓA KIỂU SỐ (FIX LỖI CHÍNH)
# =========================
df["attendance_rate"] = pd.to_numeric(df["attendance_rate"], errors="coerce")
df["score_python"] = pd.to_numeric(df["score_python"], errors="coerce")

# =========================
# BÀI 2 - Chuẩn hóa class_name + gender
# =========================
df["class_name"] = (
    df["class_name"]
    .astype("string")
    .str.replace("-", " ", regex=False)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.upper()
    .replace({
        "CNTT1": "CNTT 1",
        "CNTT2": "CNTT 2",
        "CNTT3": "CNTT 3"
    })
)

df["gender"] = (
    df["gender"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace({
        "nam": "Nam",
        "male": "Nam",
        "nữ": "Nữ",
        "nu": "Nữ",
        "female": "Nữ"
    })
)

# =========================
# BÀI 3 - Xử lý missing
# =========================
df["gender"] = df["gender"].fillna("Không rõ")
df["attendance_rate"] = df["attendance_rate"].fillna(df["attendance_rate"].median())
df["phone"] = df["phone"].fillna("Chưa cập nhật")

# =========================
# BÀI 4 - Xóa trùng
# =========================
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["student_id"], keep="first")

# =========================
# BÀI 5 - Xử lý score
# =========================
invalid_score = ~df["score_python"].between(0, 10)
df.loc[invalid_score, "score_python"] = np.nan
df["score_python"] = df["score_python"].fillna(df["score_python"].median())

# =========================
# BÀI 6 - Chuẩn hóa chuỗi
# =========================
df["full_name"] = (
    df["full_name"]
    .astype("string")
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.title()
)

email_mask = df["email"].astype("string").str.contains(
    r"^[\w\.-]+@[\w\.-]+\.\w+$", regex=True, na=False
)
df.loc[~email_mask, "email"] = pd.NA

df["phone"] = df["phone"].astype("string").str.replace(r"\D", "", regex=True)

# =========================
# BÀI 7 - Ngày tháng
# =========================
df["birth_date"] = pd.to_datetime(
    df["birth_date"],
    errors="coerce",
    dayfirst=True
)

# =========================
# BÀI 8 - Phân nhóm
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
# BÀI 9 - Outlier attendance
# =========================
q1 = df["attendance_rate"].quantile(0.25)
q3 = df["attendance_rate"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

df["is_outlier"] = (
    (df["attendance_rate"] < lower) |
    (df["attendance_rate"] > upper)
)

# =========================
# BÀI 10 - Lưu file
# =========================
df.to_csv("student_performance_clean.csv", index=False, encoding="utf-8-sig")

print("\nĐã lưu file student_performance_clean.csv")

print("\n=== Dữ liệu sau làm sạch ===")
print(df)