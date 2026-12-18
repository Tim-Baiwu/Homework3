import threading
import time


class BankAccount:
    def __init__(self, balance, protected=True):
        self.balance = balance
        self.lock = threading.Lock()
        self.protected = protected
        self.log = []

    def change(self, amount):
        old = self.balance
        success = old + amount >= 0
        if success:
            time.sleep(0.002)  # Даём другим потокам шанс прочитать старый баланс.
            self.balance = old + amount
        self.log.append((amount, success, self.balance))
        return success

    def withdraw(self, amount):
        if self.protected:
            with self.lock:
                return self.change(-amount)
        return self.change(-amount)

    def deposit(self, amount):
        if self.protected:
            with self.lock:
                return self.change(amount)
        return self.change(amount)


def run(protected):
    initial = 10000
    account = BankAccount(initial, protected)
    threads = []
    for i in range(5):
        threads.append(threading.Thread(target=account.deposit, args=(500,)))
        threads.append(threading.Thread(target=account.withdraw, args=(700,)))
        threads.append(threading.Thread(target=account.withdraw, args=(300,)))
        threads.append(threading.Thread(target=account.withdraw, args=(700,)))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    print("С Lock" if protected else "Без Lock", "Начальный баланс:", initial)
    expected = initial
    count = 0
    correct = len(account.log) == 20
    for amount, success, balance in account.log:
        print(amount, "Успех" if success else "Отказ", "Остаток:", balance)
        if success != (expected + amount >= 0):
            correct = False
        if success:
            expected += amount
            count += 1
        if expected != balance or balance < 0:
            correct = False
    print("Успешно:", count, "Отказов:", len(account.log) - count)
    print("Баланс:", account.balance, "По журналу:", expected)
    print("Проверка:", correct and account.balance == expected)
    if protected:
        assert correct and account.balance == expected == 4000


if __name__ == "__main__":
    run(False)
    run(True)
