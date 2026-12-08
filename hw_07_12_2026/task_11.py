import ssl
import threading
import time
import urllib.request


ssl_context = ssl._create_unverified_context()

urls = [
    "https://example.com",
    "https://python.org",
    "https://httpbin.org",
    "https://iana.org"
]

def download_page(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req, context=ssl_context, timeout=10)
        html = response.read()
        print(f"Завантажено {url} | Розмір: {len(html)} байт")
    except Exception as e:
        print(f"Помилка при завантаженні {url}: {e}")


print("--- Запуск звичайного завантаження ---")
start = time.time()

for url in urls:
    download_page(url)

end = time.time()
print(f"Час звичайного завантаження: {end - start:.4f} сек.\n")


print("--- Запуск багатопотокового завантаження ---")
start = time.time()

threads = []

for url in urls:
    t = threading.Thread(target=download_page, args=(url,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()
print(f"Час багатопотокового завантаження: {end - start:.4f} сек.")
