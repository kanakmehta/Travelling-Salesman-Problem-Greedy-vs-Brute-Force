# Import union-find (or write one)
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0]*n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False  # already in same fragment — would form a cycle
        # union by rank
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        else:
            self.parent[rb] = ra
            if self.rank[ra] == self.rank[rb]:
                self.rank[ra] += 1
        return True

def greedy_tracker_tsp(dist_matrix):
    n = len(dist_matrix)
    uf = UnionFind(n)
    tour_edges = []  # store pairs (i, j) for chosen edges

    # For simplicity, consider all possible edges sorted by distance
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            edges.append((dist_matrix[i][j], i, j))
    edges.sort()

    for (d, i, j) in edges:
        # Try to connect i and j
        if uf.union(i, j):
            tour_edges.append((i, j))
            # early stop: once we have n-1 edges, break
            if len(tour_edges) == n - 1:
                break

    # Then, build a tour from these edges
    # (You need a method to construct a cycle from the tree of edges.)
    # One way: build adjacency list, then do a DFS to create cycle.

    # Example of building adjacency:
    adj = {i: [] for i in range(n)}
    for (i, j) in tour_edges:
        adj[i].append(j)
        adj[j].append(i)

    # Now create the path/cycle
    visited = [False] * n
    path = []

    def dfs(u):
        visited[u] = True
        path.append(u)
        for v in adj[u]:
            if not visited[v]:
                dfs(v)

    dfs(0)
    path.append(0)  # return to start

    return path
