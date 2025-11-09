
def dfs(node, visited, graph):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor, visited, graph)


def bfs(start, graph):
    visited = set()
    queue = [start]   
    visited.add(start)

    while queue:
        node = queue.pop(0)   
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


graph = {}

n = int(input("Enter number of nodes: "))
for i in range(n):
    node = input(f"Enter name of node {i+1}: ")
    graph[node] = []

e = int(input("Enter number of edges: "))
for i in range(e):
    u = input(f"Enter edge {i+1} start node: ")
    v = input(f"Enter edge {i+1} end node: ")
    graph[u].append(v)
    graph[v].append(u)  

print("\nGraph representation (Adjacency List):")
for node in graph:
    print(node, ":", graph[node])

start = input("\nEnter starting node for traversal: ")

print("\nDepth First Search (DFS) traversal:")
dfs(start, set(), graph)

print("\n\nBreadth First Search (BFS) traversal:")
bfs(start, graph)
