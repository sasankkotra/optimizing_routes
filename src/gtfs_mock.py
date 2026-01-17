import pandas as pd
import os
from .config import GTFS_DIR

def generate_mock_gtfs():
    """Generates minimal mock GTFS files: stops.txt, routes.txt, stop_times.txt"""
    print("Generating mock GTFS data...")
    
    # 1. stops.txt
    # Create stops around the Bangalore center defined in config
    stops_data = {
        'stop_id': [101, 102, 103, 104, 105],
        'stop_name': ['Majestic', 'Corp Circle', 'Lalbagh', 'Jayanagar', 'JP Nagar'],
        'stop_lat': [12.9767, 12.9667, 12.9496, 12.9250, 12.9063],
        'stop_lon': [77.5713, 77.5867, 77.5844, 77.5938, 77.5855]
    }
    stops_df = pd.DataFrame(stops_data)
    stops_df.to_csv(os.path.join(GTFS_DIR, 'stops.txt'), index=False)
    
    # 2. routes.txt
    routes_data = {
        'route_id': ['R1'],
        'route_short_name': ['25-A'],
        'route_long_name': ['Majestic to JP Nagar'],
        'route_type': [3] # Bus
    }
    routes_df = pd.DataFrame(routes_data)
    routes_df.to_csv(os.path.join(GTFS_DIR, 'routes.txt'), index=False)
    
    # 3. stop_times.txt
    # Simple sequence
    stop_times_data = {
        'trip_id': ['T1'] * 5,
        'arrival_time': ['08:00:00', '08:10:00', '08:20:00', '08:35:00', '08:50:00'],
        'departure_time': ['08:00:00', '08:10:00', '08:20:00', '08:35:00', '08:50:00'],
        'stop_id': [101, 102, 103, 104, 105],
        'stop_sequence': [1, 2, 3, 4, 5]
    }
    stop_times_df = pd.DataFrame(stop_times_data)
    stop_times_df.to_csv(os.path.join(GTFS_DIR, 'stop_times.txt'), index=False)
    
    print("Mock GTFS data created in data/gtfs/")

if __name__ == "__main__":
    generate_mock_gtfs()
