from timeit import repeat
import tracemalloc

# 1.1 — Count positive numbers
def count_positive(a):
    count = 0
    for x in a:
        if x > 0:
            count += 1
    return count

# 2.1 — Algorithms A, B, C, D
def algorithm_a(n):
    return n + 1

def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count

def algorithm_c(n):
    count = 0
    for i in range(n):
        count += 1
    return count

def algorithm_d(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

# 2.2 — Execution time in microseconds
def measure_time(func, n, number):
    times = repeat(
        lambda: func(n),
        repeat=3,
        number=number
    )
    return min(times) / number * 1_000_000

# 3.1 — Baseline
def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)

# 3.2 — Improved
def improved(a):
    total = 0
    for x in a:
        total += abs(x - 10)
    return total

# 3.3 — Peak memory in bytes
def measure_memory(func, a):
    tracemalloc.start()
    try:
        func(a)
        current, peak = tracemalloc.get_traced_memory()
        return peak
    finally:
        tracemalloc.stop()

if __name__ == "__main__":
    print("1.1")
    a = [-3, 5, 0, 7, -2, 4]
    print(count_positive(a))

    print("\n1.4")
    print(count_positive([]))
    print(count_positive([-1, -3, -5]))
    print(count_positive([2, -3, 0, 5]))

    print("\n2.1")
    print("A(12):", algorithm_a(12))
    print("B(12):", algorithm_b(12))
    print("C(12):", algorithm_c(12))
    print("D(12):", algorithm_d(12))
    print("B(100):", algorithm_b(100))

    print("\n2.2")
    for n in [100, 200, 400]:
        print("n =", n)
        print("A:", measure_time(algorithm_a, n, 1000))
        print("B:", measure_time(algorithm_b, n, 1000))
        print("C:", measure_time(algorithm_c, n, 100))
        print("D:", measure_time(algorithm_d, n, 5))

    print("\n3.1")
    print(baseline([8, 13, 10, 6]))

    print("\n3.2")
    for a in [[8, 13, 10, 6], [], [5, 10, 15]]:
        print(a, "Baseline:", baseline(a), "Improved:", improved(a))

    print("\n3.3")
    for n in [1000, 10000]:
        a = list(range(n))
        print("n =", n)
        print("Baseline:", measure_memory(baseline, a))
        print("Improved:", measure_memory(improved, a))
