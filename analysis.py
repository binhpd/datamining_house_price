import pandas as pd
import os

# Đường dẫn đến file Parquet
FILE_PATH = "data/vietnam_real_estate_full_2.parquet"

def analyze_data():
    if not os.path.exists(FILE_PATH):
        print(f"Lỗi: Không tìm thấy file tại {FILE_PATH}")
        return

    print(f"--- Đang tải dữ liệu từ {FILE_PATH} ---")
    # Đọc mẫu 5000 dòng để phân tích nhanh, nếu muốn đọc hết hãy bỏ .head() hoặc .sample()
    df = pd.read_parquet(FILE_PATH)
    
    print(f"\n[1] Tổng số dòng: {len(df):,}")
    print(f"[2] Tổng số cột: {len(df.columns)}")
    
    print("\n[3] Danh sách các trường và kiểu dữ liệu:")
    print(df.info())
    
    print("\n[4] 5 dòng dữ liệu đầu tiên:")
    pd.set_option('display.max_columns', None)  # Hiển thị tất cả các cột
    pd.set_option('display.width', 1000)        # Tăng chiều rộng hiển thị
    print(df.head())
    
    print("\n[5] Thống kê mô tả (Các cột số):")
    print(df.describe())
    
    print("\n[6] Tỷ lệ dữ liệu bị thiếu (%):")
    missing_percent = (df.isnull().sum() / len(df)) * 100
    print(missing_percent[missing_percent > 0].sort_values(ascending=False))

    # Phân tích sơ bộ theo Thành phố (City)
    if 'city' in df.columns:
        print("\n[7] Top 10 Thành phố có nhiều tin đăng nhất:")
        print(df['city'].value_counts().head(10))

    # Phân tích sơ bộ theo Loại hình (Property Type)
    if 'property_type' in df.columns:
        print("\n[8] Phân bố loại hình bất động sản:")
        print(df['property_type'].value_counts())

if __name__ == "__main__":
    analyze_data()
