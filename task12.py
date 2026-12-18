import time
from concurrent.futures import ProcessPoolExecutor


def simulate(city):
    population, infected = city
    # Учебная модель: на каждом шаге добавляем долю оставшихся жителей.
    for step in range(1000):
        infected += 0.005 * infected * (1 - infected / population)
    return round(infected)


if __name__ == "__main__":
    for count in [4, 100, 1000]:
        cities = [(10000 + i * 100, 10 + i) for i in range(count)]
        print("Число пунктов:", count)
        for mode in ["По очереди", "Пул"]:
            total = 0
            for repeat in range(3):
                start = time.perf_counter()
                if mode == "По очереди":
                    results = [simulate(city) for city in cities]
                    expected = results
                else:
                    with ProcessPoolExecutor(max_workers=4) as pool:
                        results = list(pool.map(simulate, cities, chunksize=10 if count > 4 else 1))
                total += time.perf_counter() - start
                assert results == expected
            print(mode, "Первые 4:", results[:4], "Среднее время:", total / 3)
        print("Все результаты совпали.")
