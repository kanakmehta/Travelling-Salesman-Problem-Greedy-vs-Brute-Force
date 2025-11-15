# plot_tour.py
import matplotlib.pyplot as plt

def plot_tour(tour, coords, title="TSP Tour"):
    """
    Plot the tour
    tour: list of node indices in order
    coords: list of (x, y) tuples for each city
    """
    x = [coords[i][0] for i in tour]
    y = [coords[i][1] for i in tour]
    plt.figure(figsize=(6,6))
    plt.plot(x, y, 'o-', color='blue')
    for i, (xi, yi) in enumerate(coords):
        plt.text(xi, yi, str(i), color='red', fontsize=12)
    plt.title(title)
    plt.show()
