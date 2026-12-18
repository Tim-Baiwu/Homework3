import multiprocessing as mp
import random


def first(outgoing, incoming, pipe):
    random.seed(42)
    numbers = [random.randint(1, 100) for i in range(100)]
    if pipe:
        outgoing.send(numbers)
        result = incoming.recv()
        outgoing.close()
    else:
        outgoing.put(numbers)
        result = incoming.get()
        outgoing.close()
        incoming.close()
    print("Сумма, среднее, минимум, максимум:", result)
    assert result == (sum(numbers), sum(numbers) / 100, min(numbers), max(numbers))


def second(incoming, outgoing, pipe):
    if pipe:
        numbers = incoming.recv()
    else:
        numbers = incoming.get()
    total = sum(numbers)
    result = (total, total / len(numbers), min(numbers), max(numbers))
    if pipe:
        outgoing.send(result)
        outgoing.close()
    else:
        outgoing.put(result)
        incoming.close()
        outgoing.close()


if __name__ == "__main__":
    for pipe in [True, False]:
        if pipe:
            print("Pipe")
            a, b = mp.Pipe()
            sender = mp.Process(target=first, args=(a, a, True))
            receiver = mp.Process(target=second, args=(b, b, True))
        else:
            print("Queue")
            a, b = mp.Queue(), mp.Queue()
            sender = mp.Process(target=first, args=(a, b, False))
            receiver = mp.Process(target=second, args=(a, b, False))
        sender.start()
        receiver.start()
        sender.join()
        receiver.join()
        a.close()
        b.close()
        assert sender.exitcode == receiver.exitcode == 0
