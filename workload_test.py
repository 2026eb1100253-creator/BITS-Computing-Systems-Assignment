
# BITS Pilani - Computing Systems Assignment
# Mission 3 - Option 1
# Investigating workload and execution time

import time

workloads = [10000, 100000, 1000000]

print("WORKLOAD PERFORMANCE EXPERIMENT")
print("--------------------------------")

for n in workloads:
    times = []

    print(f"\nWorkload size: {n:,}")

    for run in range(3):
        start = time.perf_counter()

        total = 0

        for i in range(1, n + 1):
            total += i * i

        end = time.perf_counter()

        elapsed = end - start
        times.append(elapsed)

        print(f"Run {run + 1}: {elapsed:.6f} seconds")

    average = sum(times) / len(times)

    print(f"Sum of squares: {total}")
    print(f"Average time: {average:.6f} seconds")

print("\nExperiment completed successfully.")
