import asyncio
import random
import time


async def fetch_data(source_id):
    async with semaphore:
        print("Запрос", source_id)
        await asyncio.sleep(random.randint(1, 5))
        if random.random() < 0.3:
            raise ConnectionError("Источник недоступен")
        return source_id, f"Данные источника {source_id}"


async def main():
    global semaphore
    semaphore = asyncio.Semaphore(4)
    start = time.perf_counter()
    tasks = [fetch_data(i) for i in range(1, 11)]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    errors = []
    for i, result in enumerate(results, 1):
        if isinstance(result, Exception):
            errors.append(i)
        else:
            assert result[0] == i
            print(result)
    assert len(results) == 10
    print("Ошибки:", errors)
    print("Время:", time.perf_counter() - start)


if __name__ == "__main__":
    asyncio.run(main())
