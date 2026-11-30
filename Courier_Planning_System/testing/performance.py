import time
import os
import matplotlib.pyplot as plt

from testing.test_data import generate_parcels

from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor


# Measure average execution time

def measure_time(function):

    total_time = 0

    for i in range(5):

        start = time.perf_counter()

        function()

        end = time.perf_counter()

        total_time += end - start

    return (total_time / 5) * 1000


# Generate a connected graph for testing

def generate_graph(number):

    graph = {}

    for i in range(number):
        graph["L" + str(i)] = {}

    for i in range(number - 1):

        a = "L" + str(i)
        b = "L" + str(i + 1)

        graph[a][b] = 2
        graph[b][a] = 2

    for i in range(number - 2):

        a = "L" + str(i)
        b = "L" + str(i + 2)

        graph[a][b] = 5
        graph[b][a] = 5

    return graph


# Dataset sizes

sizes = [10, 50, 100]

merge_times = []
knapsack_times = []
dijkstra_times = []
tsp_times = []


print("\n========== PHASE 4: PERFORMANCE TESTING ==========")

print("\nAverage Execution Time (milliseconds)\n")

print("Size\tMerge Sort\tKnapsack\tDijkstra\tTSP")


for size in sizes:

    # Generate parcel data

    parcels = generate_parcels(size)

    # Generate graph data

    graph = generate_graph(size)

    destinations = [
        "L" + str(i)
        for i in range(1, max(2, size // 10) + 1)
    ]

    capacity = 50

    # Merge Sort

    merge_time = measure_time(
        lambda: merge_sort(parcels)
    )

    # Knapsack

    knapsack_time = measure_time(
        lambda: knapsack(parcels, capacity)
    )

    # Dijkstra

    dijkstra_time = measure_time(
        lambda: dijkstra(graph, "L0")
    )

    # Nearest Neighbor TSP

    tsp_time = measure_time(
        lambda: nearest_neighbor(
            graph, "L0", destinations
        )
    )

    merge_times.append(merge_time)
    knapsack_times.append(knapsack_time)
    dijkstra_times.append(dijkstra_time)
    tsp_times.append(tsp_time)

    print(
        size, "\t",
        round(merge_time, 4), "\t\t",
        round(knapsack_time, 4), "\t\t",
        round(dijkstra_time, 4), "\t\t",
        round(tsp_time, 4)
    )

    # Correctness checks

    sorted_parcels = merge_sort(parcels)

    selected, total_weight, total_value, dp = knapsack(
        sorted_parcels, capacity
    )

    distances, previous = dijkstra(graph, "L0")

    route, distance, legs = nearest_neighbor(
        graph, "L0", destinations
    )

    assert total_weight <= capacity
    assert sorted_parcels == sorted(
        parcels, key=lambda p: p["deadline"]
    )
    assert distances["L0"] == 0
    assert route[0] == "L0"
    assert route[-1] == "L0"
    assert set(route[1:-1]) == set(destinations)

print("\nAll correctness checks passed!")


# Create runtime comparison graph

plt.plot(sizes, merge_times, marker="o", label="Merge Sort")

plt.plot(sizes, knapsack_times, marker="o", label="Knapsack")

plt.plot(sizes, dijkstra_times, marker="o", label="Dijkstra")

plt.plot(sizes, tsp_times, marker="o", label="Nearest Neighbor TSP")

plt.title("Algorithm Runtime Comparison")

plt.xlabel("Dataset Size")

plt.ylabel("Average Execution Time (milliseconds)")

plt.legend()

plt.grid(True)

# Save graph

os.makedirs("outputs", exist_ok=True)

plt.savefig("outputs/runtime_graph.png")

plt.show()

print("\nRuntime graph saved in outputs/runtime_graph.png")

print("\n========== PHASE 4 COMPLETED ==========")