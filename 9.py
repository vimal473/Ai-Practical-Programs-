# Practical 9: Travelling Salesman Problem
# Exact solution (brute force) + Nearest Neighbour heuristic for comparison
from itertools import permutations

def tour_cost(dist, tour):
    return sum(dist[tour[i]][tour[(i + 1) % len(tour)]] for i in range(len(tour)))

def tsp_brute_force(dist):
    n = len(dist)
    best_cost, best_tour = float('inf'), None
    for perm in permutations(range(1, n)):
        tour = (0,) + perm
        cost = tour_cost(dist, tour)
        if cost < best_cost:
            best_cost, best_tour = cost, tour
    return best_tour, best_cost

def tsp_nearest_neighbour(dist, start=0):
    n = len(dist)
    unvisited = set(range(n)) - {start}
    tour = [start]
    while unvisited:
        nxt = min(unvisited, key=lambda c: dist[tour[-1]][c])
        tour.append(nxt)
        unvisited.remove(nxt)
    return tuple(tour), tour_cost(dist, tour)

if __name__ == "__main__":
    cities = ['A', 'B', 'C', 'D']
    dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0],
    ]
    t, c = tsp_brute_force(dist)
    print("Brute force (optimal):")
    print("  Route:", ' -> '.join(cities[i] for i in t) + f" -> {cities[t[0]]}")
    print("  Cost :", c)
    t, c = tsp_nearest_neighbour(dist)
    print("\nNearest Neighbour (heuristic):")
    print("  Route:", ' -> '.join(cities[i] for i in t) + f" -> {cities[t[0]]}")
    print("  Cost :", c)
