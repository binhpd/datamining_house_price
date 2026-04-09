import numpy as np
from infrastructure_assets import METRO_STATIONS, SHOPPING_MALLS, DISTRICT_CENTROIDS

def haversine(lat1, lon1, lat2, lon2):
    # Radius of the Earth in km
    R = 6371.0
    
    phi1, phi2 = np.radians(lat1), np.radians(lat2)
    dphi = np.radians(lat2 - lat1)
    dlambda = np.radians(lon2 - lon1)
    
    a = np.sin(dphi / 2.0)**2 + \
        np.cos(phi1) * np.cos(phi2) * np.sin(dlambda / 2.0)**2
    
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    return R * c

def add_proximity_features(df):
    """
    Adds distance to nearest Metro and Mall based on District center.
    """
    print("-> Calculating proximity features (Metro, Malls)...")
    
    # 1. Map District to coordinates
    df['lat'] = df['district_name'].map(lambda x: DISTRICT_CENTROIDS.get(x, (None, None))[0])
    df['lon'] = df['district_name'].map(lambda x: DISTRICT_CENTROIDS.get(x, (None, None))[1])
    
    # Drop rows where we couldn't find coordinates (should be minimal if names match)
    mask = df['lat'].notnull()
    
    # 2. Calculate distance to nearest Metro
    def get_min_dist(lat, lon, asset_dict):
        if lat is None or lon is None: return np.nan
        dists = [haversine(lat, lon, a_lat, a_lon) for a_lat, a_lon in asset_dict.values()]
        return min(dists)

    df.loc[mask, 'dist_to_metro'] = df[mask].apply(
        lambda row: get_min_dist(row['lat'], row['lon'], METRO_STATIONS), axis=1
    )
    
    # 3. Calculate distance to nearest Mall
    df.loc[mask, 'dist_to_mall'] = df[mask].apply(
        lambda row: get_min_dist(row['lat'], row['lon'], SHOPPING_MALLS), axis=1
    )
    
    # 4. Binary features
    df['near_metro'] = (df['dist_to_metro'] <= 2.0).astype(int) # Within 2km of center
    
    return df
