import asyncio
import time
import random


async def download_page(url: str):
    start = time.time()
    print(f"Завантаження сторінки {url} розпочалось...")
    await asyncio.sleep(random.randint(1, 5))
    print(f"Завантаження сторінки {url} завершилось. На завантаження пішло {(time.time() - start):.2f} сек.")

async def main(urls: list):
    await asyncio.gather(*map(download_page, urls))

urls = [
    "https://page-one.example",
    "https://page-two.example",
    "https://page-three.example",
    "https://page-four.example",
    "https://page-five.example",
    "https://page-six.example",
    "https://page-seven.example",
]



if __name__ == "__main__":
    asyncio.run(main(urls))