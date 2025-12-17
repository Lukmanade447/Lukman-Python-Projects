
import sys
import time

import matplotlib.pyplot as plt


def compute_time_to_remove(list_to_remove_from):
    start = time.perf_counter()

    #Asked Chatgpt for the If statement code
    if list_to_remove_from:
        list_to_remove_from.pop(0)  # Remove first item

    end = time.perf_counter()
    return end - start

# Initialize list sizes to test
sizes = range(100_000, 10_000_000, 500_000)
timings = []

for n in sizes:
    test_list = list(range(n))  # Create a list of size n
    timings.append(compute_time_to_remove(test_list))


plt.plot(sizes, timings, label="Remove index 0")
plt.xlabel("Size of the list (N)")
plt.ylabel("Time required")
plt.title("Time required to remove an item")
plt.legend()
plt.show()