import multiprocessing as mp
import time
import random


def process_chunk(data):
    return min(data), max(data), sum(data)


def worker(index, item, queue):
    queue.put((index, process_chunk(item)))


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


def combine(results):
    smallest = min(row[0] for row in results)
    largest = max(row[1] for row in results)
    total = sum(row[2] for row in results)
    return smallest, largest, total


if __name__ == "__main__":
    data = [random.randint(0, 100) for i in range(10_000_000)]
    size = len(data) // 4
    items = [data[i:i + size] for i in range(0, len(data), size)]
    expected = process_chunk(data)
    times = {}
    for mode in ["По очереди","Процессы"]:
        total = 0
        for repeat in range(3):
            start = time.perf_counter()
            if mode == "По очереди":
                results = [process_chunk(x) for x in items]
            elif mode == "Процессы":
                results = parallel(items)
            total += time.perf_counter() - start
            assert combine(results) == expected
            if mode == "По очереди":
                reference = results
            assert results == reference
        times[mode] = total / 3
        print(mode, "Среднее время:", round(times[mode], 5), "с")
        print("Части:", results, "Итог:", combine(results))
    print("Результаты совпали.")
    print("Ускорение:", times["По очереди"] / times["Процессы"])
