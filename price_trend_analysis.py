import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

FILE_PATH = "data/vietnam_real_estate_full_2.parquet"

def analyze_price_trends():
    print("--- Loading and parsing dates (this may take a moment for 1M rows) ---")
    # We only need a few columns for this analysis to save memory
    df = pd.read_parquet(FILE_PATH, columns=['published_at', 'price', 'area', 'province_name'])
    
    # Drop rows with missing crucial info
    df = df.dropna(subset=['published_at', 'price', 'area'])
    
    # Calculate price per m2
    df['price_per_m2'] = df['price'] / df['area']
    
    # Convert to datetime
    df['published_at'] = pd.to_datetime(df['published_at'], format='ISO8601')
    
    # Filtering outliers for price_per_m2 to get a cleaner trend
    # Typical Hanoi apartment prices are 30M - 150M / m2. 
    # Let's remove top and bottom 1% to avoid extreme noise.
    q_low = df['price_per_m2'].quantile(0.01)
    q_high = df['price_per_m2'].quantile(0.99)
    df_clean = df[(df['price_per_m2'] > q_low) & (df['price_per_m2'] < q_high)]
    
    print(f"Time Range: {df['published_at'].min()} to {df['published_at'].max()}")
    
    # Group by Month
    df_clean.set_index('published_at', inplace=True)
    monthly_trend = df_clean.resample('ME')['price_per_m2'].median()
    
    print("\n--- Median Price per m2 Trend (Monthly) ---")
    print(monthly_trend)
    
    # Hanoi specific trend
    hanoi_trend = df_clean[df_clean['province_name'] == 'Hà Nội'].resample('ME')['price_per_m2'].median()
    print("\n--- Hanoi Median Price per m2 Trend (Monthly) ---")
    print(hanoi_trend)

if __name__ == "__main__":
    analyze_price_trends()
