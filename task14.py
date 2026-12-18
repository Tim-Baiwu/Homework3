import multiprocessing as mp
import time


def withdraw(balance):
    old = balance.value
    if old < 100:
        return False
    time.sleep(0.001)
    balance.value = old - 100
    return True


def worker(balance, lock, queue):
    count = 0
    for i in range(100):
        if lock is None:
            success = withdraw(balance)
        else:
            with lock:
                success = withdraw(balance)
        if success:
            count += 1
    queue.put(count)


if __name__ == "__main__":
    for protected in [False, True]:
        balance = mp.Value("i", 100000, lock=False)
        lock = mp.Lock() if protected else None
        queue = mp.Queue()
        processes = []
        for i in range(10):
            process = mp.Process(target=worker, args=(balance, lock, queue))
            process.start()
            processes.append(process)
        count = sum(queue.get() for i in range(10))
        for process in processes:
            process.join()
        queue.close()
        expected = 100000 - count * 100
        print("С Lock" if protected else "Без Lock")
        print("Успех:", count, "Отказ:", 1000 - count)
        print("Баланс:", balance.value, "Ожидали:", expected, "Совпало:", balance.value == expected)
        if protected:
            assert count == 1000 and balance.value == expected == 0
