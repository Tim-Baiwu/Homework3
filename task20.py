import asyncio
import time


async def worker_a():
    print("Старт A")
    if blocking:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    print("Конец A")
    return "A"


async def worker_b():
    print("Старт B")
    if blocking:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    print("Конец B")
    return "B"


async def run(mode):
    global blocking
    blocking = mode == "time.sleep"
    start = time.perf_counter()
    results = await asyncio.gather(worker_a(), worker_b())
    elapsed = time.perf_counter() - start
    assert results == ["A", "B"]
    print(elapsed)
    return elapsed


async def main():
    for mode in ["time.sleep", "asyncio.sleep"]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += await run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    asyncio.run(main())
