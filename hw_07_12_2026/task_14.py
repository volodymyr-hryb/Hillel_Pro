import multiprocessing
import sys
import time


sys.set_int_max_str_digits(1_000_000)

def part_factorial(bounds):
    start, end = bounds
    res = 1
    for i in range(start, end + 1):
        res *= i
    return res

def sequential_factorial(n):
    return part_factorial((1, n))

def parallel_factorial(n, workers=multiprocessing.cpu_count()):
    step = n // workers
    ranges = [
        (i * step + 1, n if i == workers - 1 else (i + 1) * step)
        for i in range(workers)
    ]

    with multiprocessing.Pool(processes=workers) as pool:
        results = pool.map(part_factorial, ranges)

    total = 1
    for r in results:
        total *= r
    return total

if __name__ == "__main__":
    N = 100_000
    print(f"Обчислюємо {N}! (використовується ядер: {multiprocessing.cpu_count()})\n")

    t1 = time.perf_counter()
    res1 = sequential_factorial(N)
    time_seq = time.perf_counter() - t1
    s1 = str(res1)
    print(f"Послідовний варіант:")
    print(f"  Результат: {s1[:15]}...{s1[-15:]} (всього цифр: {len(s1)})")
    print(f"  Час виконання: {time_seq:.3f} сек.\n")

    t2 = time.perf_counter()
    res2 = parallel_factorial(N)
    time_par = time.perf_counter() - t2
    s2 = str(res2)
    print(f"Паралельний варіант:")
    print(f"  Результат: {s2[:15]}...{s2[-15:]} (всього цифр: {len(s2)})")
    print(f"  Час виконання: {time_par:.3f} сек.\n")

    if res1 == res2:
        print("Результати збігаються!")
    else:
        print("Помилка: результати не збігаються!")

    if time_par < time_seq:
        print(f"Паралельний варіант швидший у {time_seq / time_par:.2f} раза(ів).")
    elif time_seq < time_par:
        print(f"Послідовний варіант швидший у {time_par / time_seq:.2f} раза(ів).")
    else:
        print("Обидва варіанти виконались за однаковий час.")
