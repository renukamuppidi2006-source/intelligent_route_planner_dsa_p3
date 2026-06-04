import networkx as nx
import plotly.graph_objects as go

def create_graph_figure():

    G = nx.Graph()

    edges = [
        ("A","B"),
        ("A","C"),
        ("B","D"),
        ("C","D"),
        ("D","E"),
        ("E","F")
    ]

    G.add_edges_from(edges)

    pos = nx.spring_layout(G, seed=42)

    edge_x = []
    edge_y = []

    for edge in G.edges():
        x0,y0 = pos[edge[0]]
        x1,y1 = pos[edge[1]]

        edge_x.extend([x0,x1,None])
        edge_y.extend([y0,y1,None])

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        line=dict(width=2),
        hoverinfo="none",
        mode="lines"
    )

    node_x = []
    node_y = []

    for node in G.nodes():
        x,y = pos[node]
        node_x.append(x)
        node_y.append(y)

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=list(G.nodes()),
        textposition="top center",
        marker=dict(
            size=25
        )
    )

    fig = go.Figure(
        data=[edge_trace,node_trace]
    )

    fig.update_layout(
        showlegend=False,
        margin=dict(l=0,r=0,t=0,b=0),
        height=500
    )

    return fig