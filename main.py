# main.py
from ordered_greedy import ordered_greedy_tsp
from plot_tour import plot_tour

# Example distance matrix
dist_matrix = [
    [0, 2, 9, 10, 7],
    [1, 0, 6, 4, 3],
    [15, 7, 0, 8, 5],
    [6, 3, 12, 0, 9],
    [10, 5, 8, 9, 0]
]

# Optional coordinates for plotting (x, y)
coords = [
    (0,0),
    (1,2),
    (2,4),
    (3,1),
    (4,3)
]

# Generate tour
tour = ordered_greedy_tsp(dist_matrix, top_k=2)
print("Custom Ordered Greedy TSP tour:", tour)

# Plot tour
plot_tour(tour, coords, title="Custom Ordered Greedy TSP Tour")
