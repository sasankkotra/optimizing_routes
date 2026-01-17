import streamlit as st
import folium
from streamlit_folium import st_folium
import osmnx as ox
import networkx as nx
from src.config import DEFAULT_LOCATION, DEFAULT_ZOOM
from src.data_loader import RoadNetworkHandler, GTFSHandler
from src.optimizer import RouteOptimizer
from src.demand_model import DemandPredictor
import pandas as pd
import numpy as np

st.set_page_config(layout="wide", page_title="Dynamic Bus Route Optimization")

@st.cache_resource
def load_resources():
    st.write("Loading resources... (this happens once)")
    
    # Load Road Network
    rn = RoadNetworkHandler(location=DEFAULT_LOCATION, dist=2000)
    G = rn.load_graph_from_osm()
    
    # Load GTFS (Mock)
    gtfs = GTFSHandler()
    gtfs.load_data()
    
    # Load Model (Optional for now)
    predictor = DemandPredictor()
    # predictor.load_model() # Uncomment if model is trained
    
    return rn, gtfs, predictor

def main():
    st.title("🚌 AI-Driven Dynamic Bus Route Optimization")
    st.markdown("Optimize public transport routes based on **predicted demand** and **real-time traffic**.")
    
    # Sidebar
    st.sidebar.header("Configuration")
    
    current_hour = st.sidebar.slider("Time of Day (Hour)", 0, 23, 8, format="%d:00")
    
    st.sidebar.subheader("Optimization Weights")
    traffic_imp = st.sidebar.slider("Traffic Importance", 0.0, 2.0, 1.0)
    demand_imp = st.sidebar.slider("Demand Importance", 0.0, 2.0, 0.5)
    
    show_congestion = st.sidebar.checkbox("Show Congestion Heatmap", value=False)
    
    # Load Data
    try:
        rn, gtfs, predictor = load_resources()
    except Exception as e:
        st.error(f"Error loading resources: {e}")
        return

    # Optimizer
    optimizer = RouteOptimizer(rn)
    # Hack to update global config weights dynamically? 
    # For now, we passed weights in config, but let's assume we can modify them or pass them
    # Update graph weights
    # We need a way to pass the dynamic weights to the optimizer func or update the graph
    # For prototype, we'll just re-run update
    
    with st.spinner("Updating Network Weights..."):
        optimizer.update_graph_weights(current_hour)
        
    # Main Map Area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader(f"Live Map (Time: {current_hour}:00)")
        
        m = folium.Map(location=[12.96, 77.58], zoom_start=13)
        
        # Draw Original Route (Mock logic: just straight line or specific nodes)
        # Using Mock GTFS stops
        if gtfs.stops is not None:
             for _, stop in gtfs.stops.iterrows():
                 folium.Marker(
                     [stop['stop_lat'], stop['stop_lon']],
                     popup=stop['stop_name'],
                     icon=folium.Icon(color="blue", icon="bus", prefix="fa")
                 ).add_to(m)
        
        # Route Selection logic
        st.sidebar.subheader("Route Selection")
        
        # Get list of stops
        if gtfs.stops is not None and not gtfs.stops.empty:
            stop_names = gtfs.stops['stop_name'].tolist()
            
            # Select Origin
            origin_name = st.sidebar.selectbox("Start Stop", stop_names, index=0)
            
            # Select Destination (exclude origin)
            dest_options = [s for s in stop_names if s != origin_name]
            dest_name = st.sidebar.selectbox("End Stop", dest_options, index=len(dest_options)-1)
            
            # Get coords
            origin_row = gtfs.stops[gtfs.stops['stop_name'] == origin_name].iloc[0]
            dest_row = gtfs.stops[gtfs.stops['stop_name'] == dest_name].iloc[0]
            
            start_point = (origin_row['stop_lat'], origin_row['stop_lon'])
            end_point = (dest_row['stop_lat'], dest_row['stop_lon'])
            
            path, time_taken = optimizer.find_best_route(start_point, end_point)
            
            if path:
                # Get node coords
                G = rn.graph
                route_coords = [[G.nodes[node]['y'], G.nodes[node]['x']] for node in path]
                
                folium.PolyLine(
                    route_coords,
                    color="red",
                    weight=5,
                    opacity=0.8,
                    tooltip=f"Optimized Route (Est: {int(time_taken/60)} mins)"
                ).add_to(m)
                
                # Metadata
                st.info(f"📍 **Optimized Route Details**\n\n"
                        f"**From:** {origin_name}\n"
                        f"**To:** {dest_name}\n"
                        f"**Est. Travel Time:** {int(time_taken/60)} mins\n"
                        f"**Distance:** {len(path)} nodes")
        else:
             st.warning("No stops found in GTFS data.")
        
        st_folium(m, width="100%", height=600)
        
    with col2:
        st.subheader("Analytics")
        st.metric("Predicted Demand", "1,240 pax", "+12%")
        st.metric("Avg Speed", "18 km/h", "-2 km/h")
        
        # Chart
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['a', 'b', 'c'])
        st.line_chart(chart_data)

if __name__ == "__main__":
    main()
