# Dynamic Bus Route Optimization System

AI-driven dynamic bus route optimization system that reduces passenger travel time and operational costs by integrating demand prediction and real-time traffic conditions into public transport route planning.

## Features
- **Demand Prediction**: LSTM-based model to forecast passenger demand.
- **Dynamic Routing**: Graph-based optimization (A*/Dijkstra) considering traffic and demand.
- **Interactive Dashboard**: Streamlit-based UI for visualizing routes and metrics.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the dashboard:
   ```bash
   streamlit run app.py
   ```

## Structure
- `data/`: Storage for GTFS, OSM, and model data.
- `src/`: Source code for logic (models, optimizer, data loading).
- `app.py`: Dashboard application.
