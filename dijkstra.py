# Dijkstra's Shortest Path Algorithm (User Input)

import heapq

def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, node = heapq.heappop(pq)
        if current_dist > dist[node]:
            continue

        for neighbor, weight in graph[node]:
            distance = current_dist + weight
            if distance < dist[neighbor]:
                dist[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    return dist

# User input
n = int(input("Enter number of vertices: "))
graph = {i: [] for i in range(n)}
e = int(input("Enter number of edges: "))

for i in range(e):
    u, v, w = map(int, input(f"Enter edge {i+1} (u v w): ").split())
    graph[u].append((v, w))

start = int(input("Enter starting vertex: "))
print("\nShortest distances from vertex", start)
distances = dijkstra(graph, start)

for node in distances:
    print(f"Vertex {node} -> Distance {distances[node]}")
