# Kruskal's Minimum Spanning Tree (User Input)

class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root1, root2 = self.find(x), self.find(y)
        if root1 != root2:
            self.parent[root2] = root1

def kruskal_mst(edges, n):
    edges.sort(key=lambda x: x[2])
    ds = DisjointSet(n)
    mst_cost = 0
    mst_edges = []

    for u, v, w in edges:
        if ds.find(u) != ds.find(v):
            ds.union(u, v)
            mst_cost += w
            mst_edges.append((u, v, w))

    return mst_cost, mst_edges

# User input
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))
edges = []
for i in range(e):
    u, v, w = map(int, input(f"Enter edge {i+1} (u v w): ").split())
    edges.append((u, v, w))

cost, mst = kruskal_mst(edges, n)
print("\nEdges in MST:")
for u, v, w in mst:
    print(f"{u} -- {v} == {w}")
print("Total cost of MST:", cost)
