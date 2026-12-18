import threading
import time
from queue import Queue

orders = Queue()
done = []


def producer(number):
    for i in range(1, 6):
        order = (f"{number}-{i}", "Тетрадь", i)
        orders.put(order)


def consumer(number):
    while True:
        order = orders.get()
        try:
            if order is None:
                return
            time.sleep(0.1)
            print("Работник", number, "обработал", order)
            done.append(order[0])
        finally:
            orders.task_done()


if __name__ == "__main__":
    producers = [threading.Thread(target=producer, args=(i,)) for i in range(2)]
    consumers = [threading.Thread(target=consumer, args=(i,)) for i in range(3)]
    for thread in consumers + producers:
        thread.start()
    for thread in producers:
        thread.join()
    for thread in consumers:
        orders.put(None)  # По одному сигналу остановки на работника.
    orders.join()
    for thread in consumers:
        thread.join()
    assert len(done) == len(set(done)) == 10
    print("Все заказы обработаны.")
