from fastapi import APIRouter

from app.core.graph_loader import load_graph
from app.core.router import shortest_path
from app.core.traversal import bfs, dfs

router = APIRouter()

graph = load_graph()


@router.get("/route")
def get_route(source: str, destination: str):

    path, distance = shortest_path(
        graph,
        source,
        destination
    )

    return {
        "source": source,
        "destination": destination,
        "path": path,
        "distance": distance
    }


@router.get("/bfs")
def bfs_route(start: str):
    return {
        "traversal": bfs(graph, start)
    }


@router.get("/dfs")
def dfs_route(start: str):
    return {
        "traversal": dfs(graph, start)
    }


@router.get("/stats")
def stats():
    return {
        "total_nodes": graph.number_of_nodes(),
        "total_edges": graph.number_of_edges()
    }