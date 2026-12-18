import time
import asyncio

times = {}


async def task_a():
    begin = time.perf_counter() - start
    print("a начало", round(begin, 2))
    await asyncio.sleep(3)
    end = time.perf_counter() - start
    print("a конец", round(end, 2))
    times["task_a"] = begin, end


async def task_b():
    begin = time.perf_counter() - start
    print("b начало", round(begin, 2))
    await asyncio.sleep(5)
    end = time.perf_counter() - start
    print("b конец", round(end, 2))
    times["task_b"] = begin, end


async def run(mode):
    global start
    times.clear()
    start = time.perf_counter()
    if mode == "По очереди":
        await task_a()
        await task_b()
    else:
        await asyncio.gather(task_a(), task_b())
    elapsed = time.perf_counter() - start
    print("Задача | Старт | Конец | Диаграмма")
    for name in ["task_a", "task_b"]:
        begin, end = times[name]
        duration = 3 if name == "task_a" else 5
        assert end - begin >= duration - 0.05
        bar = " " * round(begin * 4) + "=" * round((end - begin) * 4)
        print(f"{name} | {begin:5.2f} | {end:5.2f} | {bar}")
    print("Всего:", elapsed)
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
