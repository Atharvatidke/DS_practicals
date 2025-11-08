# Graph Traversal using BFS (Adjacency List) and DFS (Adjacency Matrix)

# ---------- DFS using Adjacency Matrix ----------
def dfs_matrix(graph, start, visited):
    print(start, end=" ")
    visited[start] = True
    for i in range(len(graph[start])):
        if graph[start][i] == 1 and not visited[i]:
            dfs_matrix(graph, i, visited)

# ---------- BFS using Adjacency List ----------
def bfs_list(graph, start):
    visited = [False] * len(graph)
    queue = [start]
    visited[start] = True
    while queue:
        node = queue.pop(0)  # manual queue (no deque)
        print(node, end=" ")
        for n in graph[node]:
            if not visited[n]:
                visited[n] = True
                queue.append(n)

# ---------- Input Section ----------
def create_adj_matrix(n):
    matrix = []
    print("Enter adjacency matrix:")
    for i in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)
    return matrix

def create_adj_list(n):
    adj_list = [[] for _ in range(n)]
    e = int(input("Enter number of edges: "))
    for _ in range(e):
        u, v = map(int, input("Enter connection (u v): ").split())
        adj_list[u].append(v)
        adj_list[v].append(u)  # Undirected graph
    return adj_list

# ---------- Main Menu ----------
while True:
    print("\n--- Graph Traversal Menu ---")
    print("1. Perform DFS (Adjacency Matrix)")
    print("2. Perform BFS (Adjacency List)")
    print("3. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number of locations (nodes): "))
        matrix = create_adj_matrix(n)
        start = int(input("Enter starting node (0 to n-1): "))
        print("DFS Traversal:")
        visited = [False] * n
        dfs_matrix(matrix, start, visited)

    elif ch == 2:
        n = int(input("Enter number of locations (nodes): "))
        adj_list = create_adj_list(n)
        start = int(input("Enter starting node (0 to n-1): "))
        print("BFS Traversal:")
        bfs_list(adj_list, start)

    elif ch == 3:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
