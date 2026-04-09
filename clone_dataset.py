import os
import pandas as pd
from datasets import load_dataset

# Set token before loading if the repo is private (use environment variable)
if "HF_TOKEN" not in os.environ:
    os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN", "")

REPO_ID = "tinixai/vietnam-real-estates"
SAVE_PATH = "data/vietnam_real_estate_full_2.parquet"

# Create data directory if it doesn't exist
os.makedirs(os.path.dirname(SAVE_PATH), exist_ok=True)

print("Downloading and loading dataset from Hugging Face...")
# This automatically handles all shards and downloads them efficiently
ds = load_dataset(REPO_ID, split="train")

print("Converting to Pandas...")
df = ds.to_pandas()

# If you only want to save it locally and not use the default HF cache location:
print(f"Exporting to {SAVE_PATH}...")
df.to_parquet(SAVE_PATH, index=False)

print(f"Done! Total rows: {len(df)}")