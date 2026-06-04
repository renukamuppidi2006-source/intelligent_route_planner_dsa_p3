from fastapi import FastAPI

from graph import create_graph
from router import (
    shortest_path,
    bfs,
    dfs,
    graph_statistics
)

app = FastAPI()

graph = create_graph()


@app.get("/")
def home():

    return {
        "message": "Intelligent Route Planner API Running"
    }


@app.get("/route")
def route(source: str, destination: str):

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


@app.get("/bfs")
def bfs_route(start: str):

    return {
        "traversal": bfs(graph, start)
    }


@app.get("/dfs")
def dfs_route(start: str):

    return {
        "traversal": dfs(graph, start)
    }


@app.get("/stats")
def stats():

    return graph_statistics(graph)

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )