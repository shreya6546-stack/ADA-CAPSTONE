import time
import random
import os
import matplotlib.pyplot as plt

from algorithms.insertion_sort import insertion_sort
from algorithms.merge_sort import merge_sort


# Generate sample parcel data
def generate_parcels(number):
    parcels = []

    for i in range(number):
        parcel = {
            "id": "P" + str(i + 1),
            "deadline": random.randint(1, 10000)
        }

        parcels.append(parcel)

    return parcels


# Measure average execution time
def measure_time(function):
    total_time = 0

    for i in range(5):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        total_time += end - start

    return (total_time / 5) * 1000


# Dataset sizes
sizes = [10, 50, 100]

insertion_times = []
merge_times = []

print("\nSORTING ALGORITHM PERFORMANCE")
print("----------------------------------------")
print("Input Size\tInsertion Sort\tMerge Sort")

for size in sizes:

    parcels = generate_parcels(size)

    insertion_time = measure_time(
        lambda: insertion_sort(parcels)
    )

    merge_time = measure_time(
        lambda: merge_sort(parcels)
    )

    insertion_times.append(insertion_time)
    merge_times.append(merge_time)

    print(
        size, "\t\t",
        round(insertion_time, 4), "\t\t",
        round(merge_time, 4)
    )

    # Correctness checks
    insertion_result = insertion_sort(parcels)
    merge_result = merge_sort(parcels)

    assert insertion_result == sorted(
        parcels, key=lambda p: p["deadline"]
    )

    assert merge_result == sorted(
        parcels, key=lambda p: p["deadline"]
    )

print("\nBoth sorting algorithms passed correctness checks!")


# Create output folder
os.makedirs("outputs", exist_ok=True)


# Generate comparison graph
plt.figure(figsize=(9, 5))

plt.plot(
    sizes,
    insertion_times,
    marker="o",
    label="Insertion Sort"
)

plt.plot(
    sizes,
    merge_times,
    marker="s",
    label="Merge Sort"
)

plt.title("Sorting Runtime vs Input Size")
plt.xlabel("Number of Parcels (n)")
plt.ylabel("Time (ms)")
plt.legend()
plt.grid(True)

plt.savefig("outputs/chart1_sorting.png")

plt.show()

print("\nGraph saved at outputs/chart1_sorting.png")
