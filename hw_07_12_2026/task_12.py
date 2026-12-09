import multiprocessing
import random
import time


def count_sum(part):
    return sum(part)


def main():
    cores = multiprocessing.cpu_count()
    print(f"Кількість ядер процесора: {cores}")

    print("Генеруємо масив...")
    numbers = [random.randint(-100, 1000) for _ in range(10_000_000)]

    # Ділимо масив рівномірно на кількість доступних ядер
    chunk_size = len(numbers) // cores
    parts = [
        numbers[i : i + chunk_size] for i in range(0, len(numbers), chunk_size)
    ]

    print("--- Звичайний підрахунок ---")
    start = time.time()
    total_1 = sum(count_sum(part) for part in parts)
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
