import pandas as pd
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from graph_data import MAPS, build_graph
from algorithms import ALGORITHMS

st.set_page_config(page_title="AI Smart Travel Route Finder", page_icon="🗺️", layout="wide")
st.title("🗺️ AI-Based Smart Travel Route Finder")
st.caption("State-space search with BFS, DFS, Best-First and A* on a road network graph.")

map_name = st.sidebar.selectbox("Select map", list(MAPS))
G_full, unit = build_graph(map_name)
nodes = sorted(G_full.nodes)
start = st.sidebar.selectbox("Start location", nodes, index=0)
goal = st.sidebar.selectbox("Destination", nodes, index=len(nodes) - 1)
metric_label = st.sidebar.radio("Optimise for", ["Shortest distance", "Quickest time", "Lowest travel cost"])
metric = {"Shortest distance": "distance", "Quickest time": "time", "Lowest travel cost": "cost"}[metric_label]
algo_name = st.sidebar.selectbox("Algorithm", list(ALGORITHMS))
avoid_nodes = st.sidebar.multiselect("Avoid locations", [n for n in nodes if n not in (start, goal)])
max_cost = st.sidebar.number_input("Avoid roads with travel cost above (0 = off)", min_value=0.0, value=0.0)

G = G_full.copy()
G.remove_nodes_from(avoid_nodes)
if max_cost > 0:
    G.remove_edges_from([(u, v) for u, v, d in G.edges(data=True) if d["cost"] > max_cost])
units = {"distance": unit, "time": "min", "cost": "₹"}

def draw(G_full, G, result, title):
    fig, ax = plt.subplots(figsize=(8, 6))
    pos = nx.get_node_attributes(G_full, "pos")
    nx.draw_networkx_edges(G_full, pos, ax=ax, edge_color="#cccccc", width=1.5)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#888888", width=1.5)
    labels = {(u, v): d[metric] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=7, ax=ax)
    colors = []
    for n in G_full.nodes:
        if n == start: colors.append("#2ecc71")
        elif n == goal: colors.append("#e74c3c")
        elif n in avoid_nodes: colors.append("#444444")
        elif n in result["explored"]: colors.append("#f9e79f")
        else: colors.append("#d6eaf8")
    nx.draw_networkx_nodes(G_full, pos, node_color=colors, node_size=700, edgecolors="black", ax=ax)
    nx.draw_networkx_labels(G_full, pos, font_size=7, ax=ax)
    if result["path"]:
        pe = list(zip(result["path"], result["path"][1:]))
        nx.draw_networkx_edges(G, pos, edgelist=pe, edge_color="#e67e22", width=4, ax=ax)
    ax.set_title(title); ax.axis("off")
    return fig

if st.sidebar.button("Find Route 🚀", type="primary"):
    if start == goal:
        st.warning("Start and destination are the same. Choose different locations.")
    else:
        res = ALGORITHMS[algo_name](G, start, goal, metric)
        if not res["path"]:
            st.error("No route found with the current constraints. Try removing some restrictions.")
        else:
            c1, c2, c3 = st.columns(3)
            c1.metric(f"Total {metric}", f"{res['cost']} {units[metric]}")
            c2.metric("Hops (roads)", res["hops"])
            c3.metric("Nodes explored", len(res["explored"]))
            st.success("Route: " + "  ➜  ".join(res["path"]))
            st.pyplot(draw(G_full, G, res, f"{algo_name}: {start} → {goal}"))
            st.caption("🟢 start · 🔴 destination · 🟡 explored by the algorithm · 🟠 chosen route · ⚫ avoided")
        st.subheader("📊 Algorithm comparison")
        rows = []
        for name, fn in ALGORITHMS.items():
            r = fn(G, start, goal, metric)
            rows.append({"Algorithm": name,
                         "Route": " → ".join(r["path"]) if r["path"] else "No path",
                         f"Total {metric} ({units[metric]})": r["cost"],
                         "Hops": r["hops"], "Nodes explored": len(r["explored"]),
                         "Optimal?": "Yes" if name == "A* Search" else "Not guaranteed"})
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.info("A* is optimal because its heuristic (straight-line estimate) never overestimates. "
                "BFS gives the fewest roads, DFS gives any path, Best-First is fast but greedy.")
else:
    st.info("👈 Choose the map, start, destination and algorithm, then click **Find Route**.")
    st.pyplot(draw(G_full, G, {"path": None, "explored": []}, "Map preview"))
