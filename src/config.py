import os

# Base Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
GTFS_DIR = os.path.join(DATA_DIR, 'gtfs')
DEMAND_DIR = os.path.join(DATA_DIR, 'demand')
MODELS_DIR = os.path.join(DATA_DIR, 'models')

# Map Settings
DEFAULT_LOCATION = [12.9716, 77.5946] # Bangalore Coordinates
DEFAULT_ZOOM = 12

# Optimization Parameters
TRAFFIC_WEIGHT = 1.0 # Importance of traffic speed
DEMAND_WEIGHT = 0.5 # Importance of serving high demand stops

# Simulation
SIMULATION_SPEED_FACTOR = 1.0
