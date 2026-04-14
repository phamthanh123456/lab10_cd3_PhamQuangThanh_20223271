import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("students.csv")

print("=== Dữ liệu ban đầu ===")
print(df)

# =========================
# Chuẩn hóa class_name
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

# =========================
# Chuẩn hóa gender
# =========================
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
# Kết quả sau khi làm sạch
# =========================
print("\n=== Dữ liệu sau chuẩn hóa ===")
print(df)

# =========================
# Kiểm tra giá trị duy nhất
# =========================
print("\nClass_name unique:", df["class_name"].unique())
print("Gender unique:", df["gender"].unique())

# =========================
# Lưu file mới
# =========================
df.to_csv("students_cleaned.csv", index=False)

print("\nĐã lưu file students_cleaned.csv")