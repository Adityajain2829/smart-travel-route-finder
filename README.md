# AI-Based Smart Travel Route Finder

A Streamlit demonstrator that compares BFS, DFS, Greedy Best-First Search, and A* on two bundled sample road-network graphs.

## Features
- College-campus and city-road sample maps
- Route selection by distance, travel time, or estimated travel cost
- Optional avoided locations and maximum road-cost filter
- Route visualization, path metric, hop count, explored nodes, and algorithm comparison

## Requirements
Python 3.9 or newer is recommended.
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Algorithms
- BFS finds a path with the fewest edges; it does not minimize weighted distance/time/cost.
- DFS returns a reachable path but does not guarantee optimality.
- Greedy Best-First expands by heuristic only and is not guaranteed optimal.
- A* combines accumulated path cost with a heuristic. For distance it uses straight-line distance; for time it uses straight-line distance divided by the maximum sample-road speed; for cost it uses zero heuristic.

## Project structure
- `app.py` — Streamlit interface and graph visualization
- `algorithms.py` — BFS, DFS, Best-First, and A*
- `graph_data.py` — bundled campus/city sample graphs
- `requirements.txt` — Python dependencies

## Limitations
These are illustrative sample graphs, not live maps, GPS, or real-time traffic. Road values are synthetic estimates. The A* cost heuristic is zero (uniform-cost behavior), not a live monetary-cost predictor.
