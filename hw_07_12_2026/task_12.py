import multiprocessing
import random
import time


def count_sum(part):
    return sum(part)

def main():
    cores = multiprocessing.cpu_count()
    print(f"Кількість ядер процесора: {cores}")

    print("Генеруємо масив...")
    numbers = [random.randint(-100, 1000) for i in range(10_000_000)]

    size = len(numbers) // 4
    parts = [
        numbers[0 : size],
        numbers[size : size * 2],
        numbers[size * 2 : size * 3],
        numbers[size * 3 :]
    ]

    print("--- Звичайний підрахунок ---")
    start = time.time()

    total_1 = 0
    for part in parts:
        total_1 += count_sum(part)

    end = time.time()
    print(f"Сума: {total_1}")
    print(f"Час: {end - start:.4f} сек.")

    print("--- Багатопроцесорний підрахунок ---")
    start = time.time()

    with multiprocessing.Pool(cores) as pool:
        results = pool.map(count_sum, parts)
        total_2 = sum(results)

    end = time.time()
    print(f"Сума: {total_2}")
    print(f"Час: {end - start:.4f} сек.")


if __name__ == "__main__":
    main()
