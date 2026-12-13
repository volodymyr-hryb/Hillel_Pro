import asyncio
import aiohttp


async def fetch_content(url: str):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                await response.read()
                return response.status
    except aiohttp.InvalidURL:
        return f"Некоректний URL: {url}"
    except aiohttp.ClientConnectorCertificateError as e:
        return f"Помилка SSL-сертифіката для {url}: {e}"
    except aiohttp.ClientConnectorError as e:
        return f"Не вдалося підключитися до {url}: {e}"
    except aiohttp.ServerDisconnectedError:
        return f"Сервер розірвав з'єднання для {url}"
    except aiohttp.ClientPayloadError as e:
        return f"Помилка під час читання відповіді від {url}: {e}"
    except aiohttp.ClientResponseError as e:
        return f"Помилка HTTP-відповіді від {url} (код {e.status}): {e.message}"
    except asyncio.TimeoutError:
        return f"Перевищено час очікування для {url}"
    except aiohttp.ClientError as e:
        return f"Інша помилка клієнта для {url}: {e}"

async def fetch_all(urls: list):
    status = await asyncio.gather(*map(fetch_content, urls))
    for url, status in zip(urls, status):
        print(f"URL: {url}, Status: {status}")



if __name__ == "__main__":
    asyncio.run(fetch_all([
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/4",
        "https://httpbin.org/wrong/",
        "https://httpbin.org/delay/1",
        "https://hard.rozetka.com.ua/ua/videocards/c80087/"
    ]))