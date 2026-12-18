import threading
import time

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for i in range(100_000):
        if protected:
            with lock:
                counter += 1
        else:
            counter += 1


def run(mode):
    global counter, protected
    counter = 0
    protected = mode == "С Lock"
    start = time.perf_counter()
    threads = [threading.Thread(target=increment) for i in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    elapsed = time.perf_counter() - start
    print("Получили:", counter, "Ожидали: 500000", "Совпало:", counter == 500000)
    if protected:
        assert counter == 500000
    return elapsed


def main():
    for mode in ["Без Lock", "С Lock"]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    main()
