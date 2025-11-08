# Kruskal's Algorithm for Minimum Spanning Tree (Pizza Delivery Problem)

class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w

def find(parent, i):
    while parent[i] != i:
        i = parent[i]
    return i

def union(parent, x, y):
    parent[y] = x

def kruskal(edges, n):
    edges.sort(key=lambda e: e.w)
    parent = [i for i in range(n)]
    mst = []
    total = 0

    for e in edges:
        x = find(parent, e.u)
        y = find(parent, e.v)
        if x != y:
            mst.append(e)
            total += e.w
            union(parent, x, y)
        if len(mst) == n - 1:
            break

    print("\nOptimal Delivery Routes:")
    for e in mst:
        print(f"{e.u} - {e.v} : {e.w} min")
    print("Total Minimum Delivery Time:", total, "minutes")

# ---------------- Main Menu ----------------
while True:
    print("\n--- Pizza Delivery Optimization Menu ---")
    print("1. Enter Locations and Routes")
    print("2. Find Minimum Delivery Route (Kruskal’s)")
    print("3. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number of locations: "))
        e = int(input("Enter number of connections (edges): "))
        edges = []
        print("Enter connections as: start end time")
        for _ in range(e):
            u, v, w = map(int, input().split())
            edges.append(Edge(u, v, w))
        print("Data stored successfully.")
    elif ch == 2:
        if 'edges' not in locals():
            print("Enter graph data first!")
        else:
            kruskal(edges, n)
    elif ch == 3:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
