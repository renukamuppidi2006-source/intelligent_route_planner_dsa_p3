import matplotlib.pyplot as plt
import networkx as nx

from app.core.graph_loader import load_graph

G = load_graph()

plt.figure(figsize=(8, 6))

pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2500
)

edge_labels = nx.get_edge_attributes(G, "weight")

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

plt.title("Intelligent Route Planner Graph")
plt.savefig("outputs/route_graph.png")
plt.show()