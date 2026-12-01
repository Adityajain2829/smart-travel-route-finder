"""Sample maps. Locations = nodes, roads = edges (State Space Representation)."""
import math
import networkx as nx

CAMPUS_NODES = {
    "Main Gate": (0, 0), "Admin Block": (150, 40), "Library": (300, 60),
    "Auditorium": (420, 20), "Parking": (90, 110), "Canteen": (200, 120),
    "Hostel": (450, 150), "Mech Block": (60, 230), "ECE Block": (180, 220),
    "CSE Block": (320, 200), "Sports Ground": (480, 300),
}
CAMPUS_EDGES = [
    ("Main Gate", "Admin Block", 1.1, 4800, 0), ("Main Gate", "Parking", 1.2, 4800, 0),
    ("Admin Block", "Library", 1.1, 4800, 0), ("Admin Block", "Canteen", 1.3, 4800, 0),
    ("Parking", "Canteen", 1.2, 4800, 0), ("Parking", "Mech Block", 1.3, 4800, 0),
    ("Library", "Auditorium", 1.2, 4800, 0), ("Library", "CSE Block", 1.4, 4800, 0),
    ("Canteen", "ECE Block", 1.2, 4800, 0), ("Canteen", "CSE Block", 1.3, 4800, 0),
    ("Mech Block", "ECE Block", 1.2, 4800, 0), ("ECE Block", "CSE Block", 1.1, 4800, 0),
    ("Auditorium", "Hostel", 1.3, 4800, 0), ("CSE Block", "Hostel", 1.2, 4800, 0),
    ("CSE Block", "Sports Ground", 1.3, 4800, 0), ("Hostel", "Sports Ground", 1.2, 4800, 0),
]
CITY_NODES = {
    "Bengaluru": (0, 0), "Chennai": (291, 11), "Hyderabad": (97, 488),
    "Coimbatore": (-70, -222), "Mysuru": (-103, -78), "Tirupati": (194, 67),
    "Vijayawada": (324, 388), "Madurai": (54, -344), "Kochi": (-140, -344),
    "Salem": (59, -150),
}
CITY_EDGES = [
    ("Bengaluru", "Chennai", 1.15, 70, 150), ("Bengaluru", "Tirupati", 1.2, 60, 0),
    ("Tirupati", "Chennai", 1.2, 60, 0), ("Bengaluru", "Mysuru", 1.2, 70, 100),
    ("Mysuru", "Coimbatore", 1.3, 50, 0), ("Bengaluru", "Salem", 1.2, 65, 120),
    ("Salem", "Coimbatore", 1.2, 60, 0), ("Salem", "Madurai", 1.2, 60, 0),
    ("Coimbatore", "Kochi", 1.2, 55, 0), ("Madurai", "Kochi", 1.3, 50, 0),
    ("Chennai", "Salem", 1.2, 60, 0), ("Chennai", "Madurai", 1.25, 65, 100),
    ("Hyderabad", "Bengaluru", 1.15, 70, 250), ("Hyderabad", "Vijayawada", 1.15, 70, 100),
    ("Vijayawada", "Chennai", 1.2, 65, 150), ("Hyderabad", "Tirupati", 1.4, 50, 0),
]
MAPS = {
    "College Campus (metres)": (CAMPUS_NODES, CAMPUS_EDGES, "m", 1),
    "City Road Network (km)": (CITY_NODES, CITY_EDGES, "km", 1),
}
def build_graph(map_name):
    nodes, edges, unit, _ = MAPS[map_name]
    G = nx.Graph()
    for n, (x, y) in nodes.items():
        G.add_node(n, pos=(x, y))
    for a, b, factor, speed, toll in edges:
        d = math.dist(nodes[a], nodes[b]) * factor
        d = round(d, 1)
        time = round(d / speed * 60, 1)
        cost = round(d * 0.1 + toll, 1) if unit == "km" else round(d * 0.01 + toll, 1)
        G.add_edge(a, b, distance=d, time=time, cost=cost)
    return G, unit
