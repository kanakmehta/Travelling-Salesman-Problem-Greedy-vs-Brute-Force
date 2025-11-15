# ordered_greedy_custom.py
import random
from union_find import UnionFind

def compute_node_order(dist_matrix):
    """
    Custom node order: sum of distances to all other nodes (central nodes first)
    Returns a list of node indices
    """
    n = len(dist_matrix)
    return sorted(range(n), key=lambda x: sum(dist_matrix[x]))

def ordered_greedy_tsp(dist_matrix, order=None, top_k=3):
    """
    Ordered Greedy TSP with subtour elimination and top-k randomized neighbor selection
    dist_matrix: n x n distance matrix
    order: predefined node order
    top_k: choose randomly among top-k nearest neighbors
    Returns: tour list
    """
    n = len(dist_matrix)
    if order is None:
        order = compute_node_order(dist_matrix)

    uf = UnionFind(n)
    tour_edges = []
    visited = set()

    for node in order:
        visited.add(node)
        # Compute distances to already visited nodes
        candidates = []
        for neighbor in visited:
            if neighbor == node:
                continue
            candidates.append((dist_matrix[node][neighbor], neighbor))
        if not candidates:
            continue
        candidates.sort()
        # pick randomly among top_k closest
        candidates = candidates[:min(top_k, len(candidates))]
        random.shuffle(candidates)
        for _, best_neighbor in candidates:
            if uf.union(node, best_neighbor):
                tour_edges.append((node, best_neighbor))
                break

    # Build adjacency list
    adj = {i: [] for i in range(n)}
    for i, j in tour_edges:
        adj[i].append(j)
        adj[j].append(i)

    # Build tour using DFS
    visited_nodes = [False]*n
    tour = []

    def dfs(u):
        visited_nodes[u] = True
        tour.append(u)
        for v in adj[u]:
            if not visited_nodes[v]:
                dfs(v)

    dfs(order[0])
    tour.append(order[0])  # return to start
    return tour
