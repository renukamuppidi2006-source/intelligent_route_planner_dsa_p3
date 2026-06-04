import networkx as nx

def create_graph():

    G = nx.Graph()

    G.add_weighted_edges_from([
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "D", 5),
        ("C", "D", 8),
        ("C", "E", 10),
        ("D", "E", 2),
        ("D", "F", 6),
        ("E", "F", 3)
    ])

    return G