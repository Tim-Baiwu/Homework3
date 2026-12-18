import time
import threading

times = {}


def task_a():
    begin = time.perf_counter() - start
    print("a начало", round(begin, 2))
    time.sleep(3)
    end = time.perf_counter() - start
    print("a конец", round(end, 2))
    times["task_a"] = begin, end


def task_b():
    begin = time.perf_counter() - start
    print("b начало", round(begin, 2))
    time.sleep(5)
    end = time.perf_counter() - start
    print("b конец", round(end, 2))
    times["task_b"] = begin, end


def run(mode):
    global start
    times.clear()
    start = time.perf_counter()
    if mode == "По очереди":
        task_a()
        task_b()
    else:
        first = threading.Thread(target=task_a)
        second = threading.Thread(target=task_b)
        first.start()
        second.start()
        first.join()
        second.join()
    elapsed = time.perf_counter() - start
    print("Задача | Старт | Конец | Диаграмма")
    for name in ["task_a", "task_b"]:
        begin, end = times[name]
        duration = 3 if name == "task_a" else 5
        assert end - begin >= duration - 0.01
        bar = " " * round(begin * 4) + "=" * round((end - begin) * 4)
        print(f"{name} | {begin:5.2f} | {end:5.2f} | {bar}")
    print("Всего:", elapsed)
    return elapsed


def main():
    for mode in ["По очереди", "Вместе"]:
        total = 0
        for i in range(3):
            print("\n", mode, "Запуск", i + 1)
            total += run(mode)
        print(mode, "Среднее время:", round(total / 3, 4), "с")


if __name__ == "__main__":
    main()
