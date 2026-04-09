import pandas as pd

PATH = "data/vietnam_real_estate_full_2.parquet"

# Load a small sample first to explore structure
print("Loading sample (10,000 rows)...")
df = pd.read_parquet(PATH).sample(n=10000, random_state=42)

print("\n--- INFO ---")
print(df.info())

print("\n--- SAMPLE ROWS ---")
print(df.head())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

print("\n--- CATEGORICAL COLUMNS ---")
cat_cols = df.select_dtypes(include=['object', 'category']).columns
for col in cat_cols:
    print(f"\nValue counts for {col} (Top 10):")
    print(df[col].value_counts().head(10))
