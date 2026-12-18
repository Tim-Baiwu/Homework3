import threading


class BankAccount:
    def __init__(self):
        self.balance = 10000
        self.lock = threading.RLock()

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if amount > self.balance:
                return False
            self.balance -= amount
            return True

    def withdraw_with_report(self, amount):
        with self.lock:
            before = self.balance
            success = self.withdraw(amount)
            after = self.get_balance()
            print("Было:", before, "Запрос:", amount, "Успех:", success, "Стало:", after)


if __name__ == "__main__":
    account = BankAccount()
    account.withdraw_with_report(1000)
    assert account.get_balance() == 9000
    account.lock = threading.Lock()
    # Фоновый поток не помешает выходу из программы.
    thread = threading.Thread(target=account.withdraw_with_report, args=(1000,), daemon=True)
    thread.start()
    thread.join(timeout=1)
    if thread.is_alive():
        print("Lock: поток завис при повторном захвате блокировки.")
