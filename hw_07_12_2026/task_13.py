import os
import threading
import time


files = ["file1.txt", "file2.txt", "file3.txt"]
search_word = "секрет"

print("Створюємо тестові файли...")
for file_name in files:
    with open(file_name, "w", encoding="utf-8") as f:
        for i in range(200000):
            if i == 150000:
                f.write(f"Рядок {i}: тут заховано {search_word}\n")
            else:
                f.write(f"Рядок {i}: звичайний текст для перевірки\n")


def find_text(file_name):
    count = 0
    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            if search_word in line:
                count += 1
    print(f"У файлі {file_name} знайдено збігів: {count}")


print("--- Запуск звичайного пошуку ---")
start_time = time.time()

for file_name in files:
    find_text(file_name)

end_time = time.time()
print(f"Час звичайного пошуку: {end_time - start_time:.4f} сек.")


print("--- Запуск багатопотокового пошуку ---")
start_time = time.time()

threads = []

for file_name in files:
    t = threading.Thread(target=find_text, args=(file_name,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end_time = time.time()
print(f"Час багатопотокового пошуку: {end_time - start_time:.4f} сек.")

for file_name in files:
    os.remove(file_name)
