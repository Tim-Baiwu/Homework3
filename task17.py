import asyncio
import random
import time

delays = [random.randint(1, 4) for i in range(15)]
active = 0
peak = 0


async def process_order(order_id, semaphore):
    global active, peak
    async with semaphore:
        active += 1
        peak = max(peak, active)
        print("Заказ", order_id, "В работе:", active)
        try:
            await asyncio.sleep(delays[order_id - 1])
            return order_id, "Готово"
        finally:
            active -= 1


async def run(limit):
    global peak
    peak = 0
    semaphore = asyncio.Semaphore(limit)
    start = time.perf_counter()
    tasks = [process_order(i, semaphore) for i in range(1, 16)]
    results = await asyncio.gather(*tasks)
    elapsed = time.perf_counter() - start
    print(results, "Максимум:", peak, "Время:", elapsed)
    assert peak == limit and active == 0 and len(results) == 15
    return elapsed


async def main():
    for mode in [1, 3, 5, 15]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += await run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    asyncio.run(main())
