import time
import threading
from concurrent.futures import ThreadPoolExecutor

lock = threading.Lock()
active = 0
peak = 0
results = {}


def download(number):
    global active, peak
    name = f"file_{number}.txt"
    start = time.perf_counter()
    with lock:
        active += 1
        peak = max(peak, active)
        print("Начало", name)
    time.sleep(0.1 * (number % 3 + 1))
    with lock:
        active -= 1
        print("Готово", name)
    return name, time.perf_counter() - start


def save(number):
    result = download(number)
    with lock:
        results[number] = result


def run(mode):
    global peak
    peak = 0
    results.clear()
    start = time.perf_counter()
    if mode == "По очереди":
        for i in range(1, 11):
            save(i)
    elif mode == "Потоки":
        threads = []
        for i in range(1, 11):
            thread = threading.Thread(target=save, args=(i,))
            thread.start()
            threads.append(thread)
        for thread in threads:
            thread.join()
    else:
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(save, range(1, 11)))
    elapsed = time.perf_counter() - start
    for i in range(1, 11):
        name, seconds = results[i]
        print(name, round(seconds, 3))
    print("Пик:", peak, "Всего:", elapsed)
    assert active == 0 and (mode != "Пул" or peak <= 3)
    return elapsed


def main():
    for mode in ["По очереди", "Потоки", "Пул"]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    main()
