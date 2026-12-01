"""Search algorithms: BFS, DFS, Best-First (Greedy) and A*."""
import heapq, math
from collections import deque

def euclid(G, a, b):
    return math.dist(G.nodes[a]["pos"], G.nodes[b]["pos"])

def make_heuristic(G, metric):
    """Admissible heuristic h(n) = estimated remaining cost to the goal."""
    if metric == "distance":
        return lambda n, goal: euclid(G, n, goal)
    if metric == "time":
        vmax = max(d["distance"] / d["time"] for _, _, d in G.edges(data=True) if d["time"] > 0)
        return lambda n, goal: euclid(G, n, goal) / vmax
    return lambda n, goal: 0

def path_cost(G, path, metric):
    return round(sum(G[u][v][metric] for u, v in zip(path, path[1:])), 2)

def _result(G, path, explored, metric):
    return {"path": path, "explored": explored,
            "cost": path_cost(G, path, metric) if path else None,
            "hops": len(path) - 1 if path else None}

def bfs(G, start, goal, metric):
    q, seen, explored = deque([[start]]), {start}, []
    while q:
        path = q.popleft(); node = path[-1]; explored.append(node)
        if node == goal: return _result(G, path, explored, metric)
        for nb in G.neighbors(node):
            if nb not in seen:
                seen.add(nb); q.append(path + [nb])
    return _result(G, None, explored, metric)

def dfs(G, start, goal, metric):
    stack, seen, explored = [[start]], set(), []
    while stack:
        path = stack.pop(); node = path[-1]
        if node in seen: continue
        seen.add(node); explored.append(node)
        if node == goal: return _result(G, path, explored, metric)
        for nb in sorted(G.neighbors(node), reverse=True):
            if nb not in seen: stack.append(path + [nb])
    return _result(G, None, explored, metric)

def best_first(G, start, goal, metric):
    h = make_heuristic(G, metric)
    pq, seen, explored = [(h(start, goal), [start])], set(), []
    while pq:
        _, path = heapq.heappop(pq); node = path[-1]
        if node in seen: continue
        seen.add(node); explored.append(node)
        if node == goal: return _result(G, path, explored, metric)
        for nb in G.neighbors(node):
            if nb not in seen: heapq.heappush(pq, (h(nb, goal), path + [nb]))
    return _result(G, None, explored, metric)

def a_star(G, start, goal, metric):
    h = make_heuristic(G, metric)
    pq, best_g, explored = [(h(start, goal), 0, [start])], {start: 0}, []
    closed = set()
    while pq:
        f, g, path = heapq.heappop(pq); node = path[-1]
        if node in closed: continue
        closed.add(node); explored.append(node)
        if node == goal: return _result(G, path, explored, metric)
        for nb in G.neighbors(node):
            ng = g + G[node][nb][metric]
            if ng < best_g.get(nb, float("inf")):
                best_g[nb] = ng
                heapq.heappush(pq, (ng + h(nb, goal), ng, path + [nb]))
    return _result(G, None, explored, metric)

ALGORITHMS = {"A* Search": a_star, "Best-First Search": best_first,
              "BFS": bfs, "DFS": dfs}
