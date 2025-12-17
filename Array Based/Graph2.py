import sys
import time

import matplotlib.pyplot as plt


def compute_time_to_insert(list_to_insert_to, item):
    start = time.perf_counter()
    list_to_insert_to.insert(0, item)  # Insert at index 0
    end = time.perf_counter()
    return end - start

# Initialize list sizes
sizes = range(100_000, 10_000_000, 500_000)
timings = []


for n in sizes:
    test_list = list(range(n))  # Create a list of size n
    timings.append(compute_time_to_insert(test_list, -1))

# Plot results
plt.plot(sizes, timings, label="Insert at index 0", color="red")
plt.xlabel("Size of the list (N)")
plt.ylabel("Time required")
plt.title("Time to Insert at Beginning of List of Size N")
plt.legend()
plt.show()