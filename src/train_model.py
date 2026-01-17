import pandas as pd
import os
from .demand_model import DemandPredictor
from .config import DEMAND_DIR

def train_demand_model():
    print("Loading synthetic demand data...")
    input_file = os.path.join(DEMAND_DIR, 'synthetic_demand.csv')
    if not os.path.exists(input_file):
        print("Data not found. Please run demand_generator.py first.")
        return

    df = pd.read_csv(input_file)
    # Sort just in case, though generator usually appends
    # Ideally should sort by time, but synthetic data is simple
    
    predictor = DemandPredictor(sequence_length=10) # Short sequence for small data
    predictor.train(df, epochs=5)

if __name__ == "__main__":
    train_demand_model()
