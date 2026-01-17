import os
import pandas as pd
import osmnx as ox
import networkx as nx
from .config import GTFS_DIR, DEFAULT_LOCATION

class GTFSHandler:
    def __init__(self, gtfs_dir=GTFS_DIR):
        self.gtfs_dir = gtfs_dir
        self.routes = None
        self.stops = None
        self.stop_times = None

    def load_data(self):
        """Loads GTFS txt files into pandas DataFrames."""
        try:
            self.routes = pd.read_csv(os.path.join(self.gtfs_dir, 'routes.txt'))
            self.stops = pd.read_csv(os.path.join(self.gtfs_dir, 'stops.txt'))
            self.stop_times = pd.read_csv(os.path.join(self.gtfs_dir, 'stop_times.txt'))
            print("GTFS Data Loaded Successfully")
        except FileNotFoundError as e:
            print(f"Error loading GTFS data: {e}")
            print("Ensure routes.txt, stops.txt, and stop_times.txt are in data/gtfs/")

    def get_stops_for_route(self, route_id):
        """Returns sequence of stops for a given route."""
        # This is a simplified lookup; real GTFS requires joining trips -> stop_times
        # Implementation depends on exact GTFS structure availability
        pass

class RoadNetworkHandler:
    def __init__(self, location=DEFAULT_LOCATION, dist=2000):
        self.location = tuple(location) # lat, lon
        self.dist = dist
        self.graph = None

    def load_graph_from_osm(self, network_type='drive'):
        """Downloads road network from OpenStreetMap."""
        print(f"Downloading OSM graph for location {self.location}...")
        self.graph = ox.graph_from_point(self.location, dist=self.dist, network_type=network_type)
        print(f"Graph loaded with {len(self.graph.nodes)} nodes and {len(self.graph.edges)} edges.")
        return self.graph

    def get_shortest_path(self, orig_lat, orig_lon, dest_lat, dest_lon):
        """Calculates shortest path between two points using OSM graph."""
        if not self.graph:
            raise ValueError("Graph not loaded. Call load_graph_from_osm() first.")
        
        orig_node = ox.distance.nearest_nodes(self.graph, orig_lon, orig_lat)
        dest_node = ox.distance.nearest_nodes(self.graph, dest_lon, dest_lat)
        
        path = nx.shortest_path(self.graph, orig_node, dest_node, weight='length')
        return path

    def get_nearest_node(self, coords):
        """Finds the nearest graph node to a (lat, lon) tuple."""
        if not self.graph:
             raise ValueError("Graph not loaded")
        return ox.distance.nearest_nodes(self.graph, coords[1], coords[0])
