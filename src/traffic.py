import random
from .config import TRAFFIC_WEIGHT

class TrafficSimulator:
    def __init__(self):
        pass

    def get_speed_modifier(self, edge, current_hour):
        """
        Returns a speed modifier (0.1 to 1.0) based on simulated traffic.
        1.0 = Max speed (free flow)
        0.1 = Heavy congestion
        """
        # Simple simulation:
        # Peak hours: 8-10 AM, 5-7 PM
        is_peak = (8 <= current_hour <= 10) or (17 <= current_hour <= 19)
        
        base_speed = 1.0
        
        if is_peak:
            # Random congestion on edges
            # In a real app, this would use the edge's 'highway' type
            congestion = random.uniform(0.3, 0.7)
            return base_speed * congestion
        else:
            return base_speed * random.uniform(0.8, 1.0)

    def calculate_travel_time(self, length, speed_limit, speed_modifier):
        """Calculates travel time in seconds."""
        # Speed in km/h -> m/s: / 3.6
        if speed_limit is None:
            speed_limit = 30 # Default 30 km/h

        if isinstance(speed_limit, list):
            speed_limit = speed_limit[0]
        
        if isinstance(speed_limit, str):
            # Handle list strings like "30; 40"
            try:
                speed_limit = float(speed_limit.split(';')[0]) # Use first value for simplicity
            except ValueError:
                 speed_limit = 30

        real_speed = float(speed_limit) * speed_modifier
        if real_speed < 1: real_speed = 1 # Minimum speed
        
        return length / (real_speed / 3.6)
