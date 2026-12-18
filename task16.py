import asyncio
import random
import time

# Одинаковые задержки для обоих способов.
delays = [random.randint(1, 4) for i in range(10)]
started = []
finished = []


async def process_order(order_id):
    started.append(order_id)
    print("Начало", order_id)
    await asyncio.sleep(delays[order_id - 1])
    finished.append(order_id)
    return order_id, "Готово"


async def run(mode):
    started.clear()
    finished.clear()
    start = time.perf_counter()
    if mode == "По очереди":
        results = []
        for i in range(1, 11):
            results.append(await process_order(i))
    else:
        results = await asyncio.gather(*(process_order(i) for i in range(1, 11)))
    elapsed = time.perf_counter() - start
    print("Старт:", started, "Финиш:", finished)
    print(results, elapsed)
    assert sorted(finished) == list(range(1, 11))
    return elapsed


async def main():
    for mode in ["По очереди", "Вместе"]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += await run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    asyncio.run(main())
