def get_graph():
    graph = {}
    print("Enter edges in format: from to cost (type 'done' to finish):")
    while True:
        entry = input()
        if entry.lower() == 'done':
            break
        u, v, c = entry.split()
        c = int(c)
        if u not in graph:
            graph[u] = {}
        if v not in graph:
            graph[v] = {}
        graph[u][v] = c
    return graph

def get_heuristics(nodes, goal):
    h = {}
    print(f"Enter estimated cost from each node to goal '{goal}':")
    for node in nodes:
        h[node] = int(input(f"{node} → {goal}: "))
    return h

def a_star(graph, h, start, goal):
    open_list = [start]
    closed_list = []
    g = {start: 0}
    parent = {start: None}

    while open_list:
        current = min(open_list, key=lambda x: g[x] + h[x])
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1], g[goal]
        
        open_list.remove(current)
        closed_list.append(current)

        for neighbor in graph[current]:
            if neighbor in closed_list:
                continue
            new_g = g[current] + graph[current][neighbor]
            if neighbor not in open_list or new_g < g.get(neighbor, float('inf')):
                g[neighbor] = new_g
                parent[neighbor] = current
                if neighbor not in open_list:
                    open_list.append(neighbor)
    
    return None, float('inf')
graph = get_graph()
start = input("Enter start node: ").strip()
goal = input("Enter goal node: ").strip()
all_nodes = set(graph.keys())
for edges in graph.values():
    all_nodes.update(edges.keys())
h = get_heuristics(all_nodes, goal)
path, cost = a_star(graph, h, start, goal)

if path:
    print("Path:", ' → '.join(path))
    print("Cost:", cost)
else:
    print("No path found.")
