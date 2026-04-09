import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

FILE_PATH = "data/hanoi_apartments_advanced.parquet"

def run_clustering():
    print("--- Loading Advanced Dataset for Clustering ---")
    df = pd.read_parquet(FILE_PATH)
    
    # 1. Prepare data
    # We need price_per_m2, area, and dist_to_metro
    df['price_per_m2'] = df['price'] / df['area']
    cols = ['price_per_m2', 'area', 'dist_to_metro']
    
    # Aggressive cleaning of outliers for better clustering
    # Apartments in Hanoi: 15M - 300M / m2, Area: 20 - 400 m2
    mask = (df['price_per_m2'] >= 15_000_000) & (df['price_per_m2'] <= 350_000_000) & \
           (df['area'] >= 20) & (df['area'] <= 400)
    
    df_cluster = df[mask].dropna(subset=cols).copy()
    print(f"Data count after aggressive cleaning: {len(df_cluster):,}")
    
    # Using a sample if the dataset is too large for quick elbow, but 86k is fine
    X = df_cluster[cols]
    
    # 2. Scaling is MANDATORY for K-Means
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # 3. Find optimal K (Elbow method)
    # To save time in the terminal, we'll just use a fixed K=4 or 5 based on common segments, 
    # but I'll calculate inertia for a few to show the idea.
    distortions = []
    K_range = range(2, 8)
    for k in K_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X_scaled)
        distortions.append(km.inertia_)
    
    print("\nInertia for K=2 to 7:")
    for k, d in zip(K_range, distortions):
        print(f"K={k}: {d:.2f}")

    # Selecting K=4 as a common market segmentation (Affordable, Mid-range, Premium, Luxury/Large)
    optimal_k = 4
    print(f"\n-> Applying K-Means with K={optimal_k}...")
    kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
    df_cluster['cluster'] = kmeans.fit_predict(X_scaled)
    
    # 4. Interpret Clusters
    summary = df_cluster.groupby('cluster')[cols].agg(['mean', 'median', 'count'])
    print("\n--- Cluster Summary ---")
    print(summary)
    
    # Identify segments based on price and location
    # This is a bit manual but based on the results:
    # High price + low distance = Premium Central
    # Low price + high distance = Affordable Outer
    # High area = Large Penthouse/Luxury
    
    # Save the clustered data
    df_cluster.to_parquet("data/hanoi_apartments_clustered.parquet", index=False)
    print("\n--- Clustering Done! Result saved to data/hanoi_apartments_clustered.parquet ---")

if __name__ == "__main__":
    run_clustering()
