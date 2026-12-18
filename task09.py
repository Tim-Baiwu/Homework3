import multiprocessing as mp
import time



def calculate(number):
    total = 0
    for i in range(1, number + 1):
        total += i * i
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


if __name__ == "__main__":
    items = [1000000, 1200000, 1400000, 1600000]
    expected = []
    for x in items:
        squares = x * (x + 1) * (2 * x + 1) // 6
        expected.append(squares)
    times = {}
    for mode in ["По очереди","Процессы"]:
        total = 0
        for repeat in range(3):
            start = time.perf_counter()
            if mode == "По очереди":
                results = [calculate(x) for x in items]
            elif mode == "Процессы":
                results = parallel(items)
            total += time.perf_counter() - start
            assert results == expected
        times[mode] = total / 3
        print(mode, "Среднее время:", round(times[mode], 5), "с")
        print(results)
    print("Результаты совпали.")
