import pandas as pd
import numpy as np
import os
from .config import DEMAND_DIR

def generate_synthetic_demand(num_records=1000, output_file='synthetic_demand.csv'):
    """Generates synthetic passenger demand data."""
    print("Generating synthetic demand data...")
    
    # Simulate data
    np.random.seed(42)
    
    data = {
        'stop_id': np.random.randint(100, 150, num_records), # Dummy stop IDs
        'hour': np.random.randint(6, 22, num_records), # 6 AM to 10 PM
        'day_of_week': np.random.randint(0, 7, num_records), # 0=Mon, 6=Sun
        'passenger_count': np.random.poisson(lam=5, size=num_records) # Poisson distribution for counts
    }
    
    df = pd.DataFrame(data)
    
    # Add some 'peak hour' logic
    # Increase counts for morning (8-10) and evening (17-19) peaks
    mask_morning = (df['hour'] >= 8) & (df['hour'] <= 10)
    mask_evening = (df['hour'] >= 17) & (df['hour'] <= 19)
    
    df.loc[mask_morning | mask_evening, 'passenger_count'] += np.random.randint(5, 15, size=(mask_morning | mask_evening).sum())
    
    output_path = os.path.join(DEMAND_DIR, output_file)
    df.to_csv(output_path, index=False)
    print(f"Saved synthetic demand data to {output_path}")
    return df

if __name__ == "__main__":
    generate_synthetic_demand()
