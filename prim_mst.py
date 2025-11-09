# Prim's Minimum Spanning Tree (User Input)

import heapq

def prims_mst(graph, start):
    visited = set()
    pq = [(0, start)]
    total_cost = 0

    while pq:
        weight, node = heapq.heappop(pq)
        if node not in visited:
            visited.add(node)
            total_cost += weight
            for neighbor, w in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(pq, (w, neighbor))
    return total_cost

# User input
n = int(input("Enter number of vertices: "))
graph = {i: [] for i in range(n)}
e = int(input("Enter number of edges: "))

for i in range(e):
    u, v, w = map(int, input(f"Enter edge {i+1} (u v w): ").split())
    graph[u].append((v, w))
    graph[v].append((u, w))

start = int(input("Enter starting vertex: "))
print("Minimum Cost of MST:", prims_mst(graph, start))
