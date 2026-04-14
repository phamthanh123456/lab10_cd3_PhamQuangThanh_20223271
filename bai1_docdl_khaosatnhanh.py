import pandas as pd

# Đọc file CSV
df = pd.read_csv("student_performance_dirty.csv")

# Hiển thị 5 dòng đầu
print("=== 5 dòng đầu ===")
print(df.head())

# Thông tin dữ liệu (kiểu dữ liệu, số lượng non-null)
print("\n=== Thông tin dữ liệu ===")
print(df.info())

# Đếm số giá trị thiếu ở mỗi cột
print("\n=== Giá trị thiếu ===")
print(df.isna().sum())