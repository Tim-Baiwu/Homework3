import asyncio


async def worker(number):
    print(number, "выполняется")
    try:
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print(number, "получила запрос на отмену")
        raise
    return number


async def main():
    tasks = []
    for i in range(1, 6):
        tasks.append(asyncio.create_task(worker(i)))
        print(i, "создана")
    await asyncio.sleep(3)
    tasks[0].cancel()
    tasks[1].cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    for i, task in enumerate(tasks, 1):
        if task.cancelled():
            print(i, "отменена")
        else:
            assert task.result() == i
            print(i, "завершена")
    assert sum(task.cancelled() for task in tasks) == 2


if __name__ == "__main__":
    asyncio.run(main())
