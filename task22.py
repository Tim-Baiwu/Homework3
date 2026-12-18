import multiprocessing as mp
import time
import asyncio
import threading


def calculate(number):
    total = 0
    for i in range(1, number + 1):
        total += i * i + i * i * i
    return total


def worker(index, item, queue):
    queue.put((index, calculate(item)))


def parallel(items):
    queue = mp.Queue()
    processes = []
    for index, item in enumerate(items):
        process = mp.Process(target=worker, args=(index, item, queue))
        process.start()
        processes.append(process)

    # Процессы могут завершиться в любом порядке.
    results = [None] * len(items)
    for process in processes:
        index, value = queue.get()
        results[index] = value
    for process in processes:
        process.join()
    queue.close()
    return results


def thread_worker(i, number, results):
    results[i] = calculate(number)


def threaded(items):
    results = [None] * len(items)
    threads = []
    for i, number in enumerate(items):
        thread = threading.Thread(target=thread_worker, args=(i, number, results))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    return results


async def async_calculate(number):
    return calculate(number)


async def run_async(items):
    return await asyncio.gather(*(async_calculate(x) for x in items))


if __name__ == "__main__":
    items = [1000000, 1200000, 1400000, 1600000]
    expected = []
    for x in items:
        squares = x * (x + 1) * (2 * x + 1) // 6
        expected.append(squares + (x * (x + 1) // 2) ** 2)
    times = {}
    for mode in ["По очереди","Потоки","Процессы","asyncio"]:
        total = 0
        for repeat in range(3):
            start = time.perf_counter()
            if mode == "По очереди":
                results = [calculate(x) for x in items]
            elif mode == "Процессы":
                results = parallel(items)
            elif mode == "Потоки":
                results = threaded(items)
            else:
                results = asyncio.run(run_async(items))
            total += time.perf_counter() - start
            assert results == expected
        times[mode] = total / 3
        print(mode, "Среднее время:", round(times[mode], 5), "с")
        print(results)
    print("Результаты совпали.")
