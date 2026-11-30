
# Courier Planning System
# Phase 2: Package Prioritization and Box Filling

from data.parcels import parcels, vehicle_capacity
from algorithms.merge_sort import merge_sort
from algorithms.knapsack import knapsack
from data.locations import graph
from algorithms.dijkstra import dijkstra, get_path
from algorithms.tsp import nearest_neighbor


# --------------------------------
# STEP 1: Display Original Parcels
# --------------------------------

print("\n========== COURIER PLANNING SYSTEM ==========")

print("\nOriginal Parcel Details:")

for parcel in parcels:
    print(
        parcel["id"],
        "Weight:", parcel["weight"],
        "Value:", parcel["value"],
        "Deadline:", parcel["deadline"]
    )


# --------------------------------
# STEP 2: Sort Parcels using Merge Sort
# --------------------------------

sorted_parcels = merge_sort(parcels)

print("\n========== SORTED PARCELS ==========")

for parcel in sorted_parcels:
    print(
        parcel["id"],
        "Deadline:", parcel["deadline"],
        "Priority:", parcel["priority"]
    )


# --------------------------------
# STEP 3: Apply 0/1 Knapsack
# --------------------------------

selected, total_weight, total_value, dp = knapsack(
    sorted_parcels, vehicle_capacity
)


# --------------------------------
# STEP 4: Display DP Table
# --------------------------------

print("\n========== DYNAMIC PROGRAMMING TABLE ==========")

print("Items/Capacity", end="\t")

for w in range(vehicle_capacity + 1):
    print(w, end="\t")

print()

for i in range(len(dp)):

    print(i, end="\t\t")

    for j in range(vehicle_capacity + 1):
        print(dp[i][j], end="\t")

    print()


# --------------------------------
# STEP 5: Display Packing Plan
# --------------------------------

print("\n========== OPTIMIZED PACKING PLAN ==========")

print("Selected Parcels:")

for parcel in selected:
    print(
        parcel["id"],
        "Weight:", parcel["weight"], "kg",
        "Value:", parcel["value"],
        "Destination:", parcel["destination"]
    )

print("\nVehicle Capacity:", vehicle_capacity, "kg")
print("Total Weight:", total_weight, "kg")
print("Remaining Capacity:", vehicle_capacity - total_weight, "kg")
print("Maximum Total Value:", total_value)

print("\n========== PHASE 2 COMPLETED ==========")

print("\n========== PHASE 3: ROUTE PLANNING ==========")

# Get destinations of selected parcels

destinations = list(dict.fromkeys(
    parcel["destination"] for parcel in selected
))

print("\nSelected Delivery Locations:", destinations)

# Dijkstra's Algorithm

print("\n========== DIJKSTRA SHORTEST PATHS ==========")

distances, previous = dijkstra(graph, 'A')

for location in graph:

    print(
        "Warehouse A to", location,
        "=", distances[location], "km"
    )

# Display shortest path to each selected destination

print("\n========== SHORTEST DELIVERY PATHS ==========")

for destination in destinations:

    path = get_path(previous, 'A', destination)

    print(
        "A to", destination, ":",
        " -> ".join(path),
        "| Distance:", distances[destination], "km"
    )

# Nearest Neighbor TSP

print("\n========== NEAREST NEIGHBOR TSP ==========")

route, total_distance, legs = nearest_neighbor(
    graph, 'A', destinations
)

print("\nOptimized Delivery Sequence:")

print(" -> ".join(route))

print("\nIndividual Route Details:")

for leg in legs:

    print(
        leg["from"], "to", leg["to"],
        "| Path:", " -> ".join(leg["path"]),
        "| Distance:", leg["distance"], "km"
    )

print("\nTotal Delivery Distance:", total_distance, "km")

print("\n========== PHASE 3 COMPLETED ==========")
