import networkx as nx
from .data_loader import RoadNetworkHandler
from .traffic import TrafficSimulator
from .config import TRAFFIC_WEIGHT, DEMAND_WEIGHT

class RouteOptimizer:
    def __init__(self, road_network: RoadNetworkHandler):
        self.network = road_network
        self.traffic_sim = TrafficSimulator()

    def update_graph_weights(self, current_hour, stop_demands=None):
        """
        Updates graph edge weights based on traffic and demand.
        stop_demands: Dict of {stop_id: predicted_demand}
        """
        if self.network.graph is None:
            raise ValueError("Graph not loaded")

        G = self.network.graph
        
        for u, v, data in G.edges(data=True):
            # 1. Traffic Cost
            length = data.get('length', 100)
            speed_limit = data.get('maxspeed', 30)
            
            speed_mod = self.traffic_sim.get_speed_modifier(data, current_hour)
            travel_time = self.traffic_sim.calculate_travel_time(length, speed_limit, speed_mod)
            
            # 2. Demand Bonus (Negative Cost, or reduced weight)
            # Find if this edge is near a high demand stop
            # This is complex to map exactly without spatial query, 
            # so for prototype we'll assume demand is passed as map of nodes -> demand
            demand_score = 0
            if stop_demands:
                # If target node 'v' is near a stop? 
                # Simplified: if 'v' is in stop_demands (mapped node)
                demand_score = stop_demands.get(v, 0)

            # Combined Weight
            # We want to Minimize: Travel Time - (Demand * Alpha)
            # But Dijkstra requires non-negative weights.
            # So we frame it as: Weight = Travel Time * (1 / (1 + DemandFactor))
            
            demand_factor = demand_score * 0.01 # Scaling
            weight = travel_time * TRAFFIC_WEIGHT / (1 + demand_factor)
            
            # Update edge
            data['travel_time'] = travel_time
            data['optimization_weight'] = weight

    def find_best_route(self, orig_coords, dest_coords):
        """
        Finds the optimal path between two coordinates.
        returns: (path_nodes, total_travel_time)
        """
        G = self.network.graph
        orig_node = self.network.get_nearest_node(orig_coords)
        dest_node = self.network.get_nearest_node(dest_coords)
        
        try:
            path = nx.shortest_path(G, orig_node, dest_node, weight='optimization_weight')
            
            # Calculate actual time
            total_time = 0
            for i in range(len(path)-1):
                u, v = path[i], path[i+1]
                edge_data = G.get_edge_data(u, v)[0] # Multigraph
                total_time += edge_data.get('travel_time', 0)
                
            return path, total_time
            
        except nx.NetworkXNoPath:
            return None, 0
