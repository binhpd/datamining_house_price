import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

FILE_PATH = "data/hanoi_apartments_advanced.parquet"

def run_advanced_eda():
    print("--- Loading Advanced Dataset ---")
    df = pd.read_parquet(FILE_PATH)
    
    # 1. Macro Analysis
    print("\n[1] Tương quan Biến vĩ mô với Giá:")
    macro_cols = ['price', 'gold_price_sjc', 'usd_vnd_rate', 'interest_rate']
    # Filter rows with price (some might be NaN if not cleaned)
    df_macro = df[macro_cols].dropna()
    print(df_macro.corr()['price'].sort_values(ascending=False))
    
    # 2. Infra Analysis
    print("\n[2] Tác động của Metro đến Giá (Trung vị):")
    # Drop NaNs for spatial features
    df_infra = df.dropna(subset=['near_metro', 'price', 'area'])
    df_infra['price_per_m2'] = df_infra['price'] / df_infra['area']
    
    metro_impact = df_infra.groupby('near_metro')['price_per_m2'].median()
    print(metro_impact)
    
    # 3. Correlation with Mall distance
    print("\n[3] Tương quan Khoảng cách Siêu thị với Giá/m2:")
    print(f"Correlation: {df_infra['dist_to_mall'].corr(df_infra['price_per_m2']):.4f}")

    # Preliminary Insight
    diff = (metro_impact[1] - metro_impact[0]) / metro_impact[0] * 100
    print(f"\nKết luận sơ bộ: Căn hộ gần Metro (<2km) có giá/m2 trung vị chênh lệch {diff:.2f}% so với các khu vực khác.")

if __name__ == "__main__":
    run_advanced_eda()
