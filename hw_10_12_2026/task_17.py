import asyncio
import random


async def producer(queue):
    for i in range(1, 11):
        await asyncio.sleep(1)
        await queue.put(f"завдання {i}")
        print(f"Додав завдання {i}")

    for stop_signal  in range(3):
        await queue.put(None)


async def consumer(queue):
    while True:
        task = await queue.get()
        if task is None:
            break
        print(f"Взяв {task}")
        await asyncio.sleep(random.randint(2, 3))
        print(f"Виконав {task}")


async def main():
    queue = asyncio.Queue(maxsize=5)
    await asyncio.gather(
        producer(queue),
        consumer(queue),
        consumer(queue),
        consumer(queue),
    )


if __name__ == "__main__":
    asyncio.run(main())
