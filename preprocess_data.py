import pandas as pd
import os
from feature_engineering_spatial import add_proximity_features

# Paths
INPUT_PATH = "data/vietnam_real_estate_full_2.parquet"
OUTPUT_PATH = "data/hanoi_apartments_advanced.parquet"
MACRO_PATH = "data/macro_data_2025.csv"

def preprocess():
    print("--- Bắt đầu tiền xử lý dữ liệu Nâng cao (Vĩ mô & Hạ tầng) ---")
    
    if not os.path.exists(INPUT_PATH):
        print(f"Lỗi: Không tìm thấy file {INPUT_PATH}")
        return

    # 1. Load Real Estate Data
    print("-> Đang tải dữ liệu gốc...")
    df = pd.read_parquet(INPUT_PATH)
    
    # 2. Lọc: Hà Nội & Căn hộ chung cư
    df = df[
        (df['province_name'] == 'Hà Nội') & 
        (df['property_type_name'] == 'Căn hộ chung cư')
    ].copy()
    
    # 3. Tích hợp dữ liệu Vĩ mô (Macro Data)
    if os.path.exists(MACRO_PATH):
        print("-> Đang tích hợp dữ liệu Vĩ mô (Vàng, USD, Lãi suất)...")
        macro_df = pd.read_csv(MACRO_PATH)
        
        # Extract month-year for merging
        df['published_at'] = pd.to_datetime(df['published_at'], format='ISO8601')
        df['month_year'] = df['published_at'].dt.strftime('%Y-%m')
        
        # Merge
        df = df.merge(macro_df, on='month_year', how='left')
    
    # 4. Tích hợp dữ liệu Hạ tầng (Spatial Features)
    print("-> Đang tính toán khoảng cách đến Metro và Siêu thị...")
    df = add_proximity_features(df)
    
    print(f"Số lượng tin sau xử lý: {len(df):,}")

    # 5. Lưu file kết quả nâng cao
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_parquet(OUTPUT_PATH, index=False)
    
    print(f"--- Hoàn tất! File nâng cao đã được lưu tại: {OUTPUT_PATH} ---")


if __name__ == "__main__":
    preprocess()
