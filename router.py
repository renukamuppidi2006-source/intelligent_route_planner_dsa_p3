import networkx as nx
from collections import deque

# =====================================================
# DIJKSTRA SHORTEST PATH
# =====================================================

def shortest_path(graph, source, destination):

    try:

        path = nx.dijkstra_path(
            graph,
            source,
            destination,
            weight="weight"
        )

        distance = nx.dijkstra_path_length(
            graph,
            source,
            destination,
            weight="weight"
        )

        return path, distance

    except nx.NetworkXNoPath:

        return [], 0


# =====================================================
# A* SHORTEST PATH
# =====================================================

def astar_path(graph, source, destination):

    try:

        path = nx.astar_path(
            graph,
            source,
            destination,
            weight="weight"
        )

        distance = nx.path_weight(
            graph,
            path,
            weight="weight"
        )

        return path, distance

    except nx.NetworkXNoPath:

        return [], 0


# =====================================================
# BFS
# =====================================================

def bfs(graph, start):

    visited = []
    queue = deque([start])

    while queue:

        node = queue.popleft()

        if node not in visited:

            visited.append(node)

            for neighbor in graph.neighbors(node):

                if neighbor not in visited:
                    queue.append(neighbor)

    return visited


# =====================================================
# DFS
# =====================================================

def dfs(graph, start):

    visited = []
    stack = [start]

    while stack:

        node = stack.pop()

        if node not in visited:

            visited.append(node)

            for neighbor in reversed(
                list(graph.neighbors(node))
            ):

                if neighbor not in visited:
                    stack.append(neighbor)

    return visited


# =====================================================
# GRAPH STATISTICS
# =====================================================

def graph_statistics(graph):

    return {
        "nodes": graph.number_of_nodes(),
        "edges": graph.number_of_edges(),
        "density": round(
            nx.density(graph),
            3
        ),
        "connected": nx.is_connected(graph)
    }


# =====================================================
# ROUTE ANALYTICS
# =====================================================

def route_analytics(graph, path):

    if not path:
        return {}

    total_distance = 0

    for i in range(len(path) - 1):

        total_distance += graph[
            path[i]
        ][
            path[i + 1]
        ]["weight"]

    return {

        "route": " ➜ ".join(path),

        "stops": len(path),

        "distance": total_distance,

        "complexity": "O(E log V)",

        "algorithm": "Dijkstra"

    }


# =====================================================
# TRAFFIC SIMULATION
# =====================================================

def traffic_eta(distance, traffic_percent):

    eta = distance * (
        1 + traffic_percent / 100
    )

    return round(eta, 2)


# =====================================================
# ROUTE COMPARISON
# =====================================================

def compare_algorithms(
    graph,
    source,
    destination
):

    d_path, d_dist = shortest_path(
        graph,
        source,
        destination
    )

    a_path, a_dist = astar_path(
        graph,
        source,
        destination
    )

    return {

        "Dijkstra": {

            "path": d_path,

            "distance": d_dist
        },

        "A*": {

            "path": a_path,

            "distance": a_dist
        }

    }