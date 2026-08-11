import random
import time
import sys

sys.setrecursionlimit(100000)

comparisons = 0


# ---------------------------------------------------
# Partition
# ---------------------------------------------------

def partition(arr, low, high):
    global comparisons

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        comparisons += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# ---------------------------------------------------
# Deterministic Quick Sort
# ---------------------------------------------------

def deterministic_quicksort(arr, low, high):

    if low >= high:
        return

    pi = partition(arr, low, high)

    deterministic_quicksort(arr, low, pi - 1)
    deterministic_quicksort(arr, pi + 1, high)


# ---------------------------------------------------
# Randomized Quick Sort
# ---------------------------------------------------

def randomized_quicksort(arr, low, high):

    if low >= high:
        return

    # Choose random pivot
    random_index = random.randint(low, high)

    # Move random pivot to end
    arr[random_index], arr[high] = arr[high], arr[random_index]

    pi = partition(arr, low, high)

    randomized_quicksort(arr, low, pi - 1)
    randomized_quicksort(arr, pi + 1, high)


# ---------------------------------------------------
# Run Test
# ---------------------------------------------------

def run_test(sort_function, arr):

    global comparisons

    # Copy original array
    a = arr[:]

    # Reset comparison count
    comparisons = 0

    # Start timer
    start = time.perf_counter()

    # Sort
    sort_function(a, 0, len(a) - 1)

    # End timer
    elapsed = (time.perf_counter() - start) * 1000

    # Verify sorting
    if a != sorted(arr):
        print("ERROR: Array was not sorted correctly!")

    return comparisons, elapsed


# ---------------------------------------------------
# Generate Test Cases
# ---------------------------------------------------

N = 5000

test_cases = {
    "Random": [
        random.randint(1, 100000)
        for _ in range(N)
    ],

    "Sorted": list(range(N)),

    "Reverse": list(range(N, 0, -1)),

    "Nearly Sorted": list(range(N))
}


# ---------------------------------------------------
# Make Nearly Sorted
# ---------------------------------------------------

ns = test_cases["Nearly Sorted"]

for _ in range(N // 20):
    i = random.randint(0, N - 1)
    j = random.randint(0, N - 1)

    ns[i], ns[j] = ns[j], ns[i]


# ---------------------------------------------------
# Display Header
# ---------------------------------------------------

print(
    f"{'Input Type':<18}"
    f"{'DQS Comps':>12}"
    f"{'DQS Time(ms)':>15}"
    f"{'RQS Comps':>12}"
    f"{'RQS Time(ms)':>15}"
)

print("-" * 72)


# ---------------------------------------------------
# Run Tests
# ---------------------------------------------------

for case, arr in test_cases.items():

    d_comps, d_time = run_test(
        deterministic_quicksort,
        arr
    )

    r_comps, r_time = run_test(
        randomized_quicksort,
        arr
    )

    print(
        f"{case:<18}"
        f"{d_comps:>12}"
        f"{d_time:>15.2f}"
        f"{r_comps:>12}"
        f"{r_time:>15.2f}"
    )