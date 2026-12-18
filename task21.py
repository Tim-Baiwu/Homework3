import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor

intervals = [None] * 10


def request(i):
    begin = time.perf_counter() - start
    time.sleep(2)
    intervals[i] = begin, time.perf_counter() - start


async def async_request(i):
    begin = time.perf_counter() - start
    await asyncio.sleep(2)
    intervals[i] = begin, time.perf_counter() - start


async def all_requests():
    await asyncio.gather(*(async_request(i) for i in range(10)))


def run(mode):
    global start
    intervals.clear()
    intervals.extend([None] * 10)
    start = time.perf_counter()
    if mode == "Последовательно":
        for i in range(10):
            request(i)
    elif mode == "threading":
        threads = []
        for i in range(10):
            thread = threading.Thread(target=request, args=(i,))
            threads.append(thread)
            thread.start()
        for thread in threads:
            thread.join()
    elif mode == "ThreadPoolExecutor":
        with ThreadPoolExecutor(max_workers=10) as pool:
            list(pool.map(request, range(10)))
    else:
        asyncio.run(all_requests())
    elapsed = time.perf_counter() - start
    print(mode, elapsed)
    for i, (a, b) in enumerate(intervals, 1):
        assert b - a >= 1.99
        print(f"{i:2} {a:5.2f} - {b:5.2f}", " " * round(a * 2) + "=" * round((b-a) * 2))
    return elapsed


if __name__ == "__main__":
    times = {}
    for mode in ["Последовательно", "threading", "ThreadPoolExecutor", "asyncio"]:
        times[mode] = sum(run(mode) for i in range(3)) / 3
    print("Способ             | Среднее, с")
    for mode, seconds in times.items():
        print(f"{mode:18} | {seconds:.3f}")
