import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor
import math


def calculate_factorial(number):
    try:
        return math.factorial(number)
    except (ValueError, TypeError, OverflowError) as error:
        return str(error)


def worker(index, item, queue):
    queue.put((index, calculate_factorial(item)))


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


if __name__ == "__main__":
    items = list(range(1000, 21000, 1000))
    times = {}
    for mode in ["По очереди","Процессы","Пул"]:
        total = 0
        for repeat in range(3):
            start = time.perf_counter()
            if mode == "По очереди":
                results = [calculate_factorial(x) for x in items]
            elif mode == "Процессы":
                results = parallel(items)
            else:
                with ProcessPoolExecutor(max_workers=4) as pool:
                    results = list(pool.map(calculate_factorial, items))
            total += time.perf_counter() - start
            if mode == "По очереди":
                expected = results
            assert results == expected
        times[mode] = total / 3
        print(mode, "Среднее время:", round(times[mode], 5), "с")
        for x, result in zip(items, results):
            if isinstance(result, int):
                print(x, "! Размер в битах:", result.bit_length())
            else:
                print(x, result)
    print("Результаты совпали.")
