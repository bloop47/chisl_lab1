import time
import matplotlib.pyplot as plt
import math


def count_naive(a: int, b:int, c:int ) -> int:
    count = 0
    for y in range(b):
        result = 1
        for i in range(y):
            result = (a*result)% b
        if result == c:
            count += 1
    return count

def count_fastpow(a: int, b: int, c: int) -> int:
    count = 0 
    for y in range(b):
        result = pow(a, y, b)
        if result == c:
            count += 1
    return count

def count_iter(a: int, b: int, c: int) -> int:
    count = 0
    result = 1
    for y in range(b):
        if result == c:
            count += 1
        result = (a * result) % b
    return count

print("Naive:")
print(count_naive(2, 7, 4))
print(count_naive(2, 7, 3))
print(count_naive(3, 11, 1))
print(count_naive(0, 7, 0))
print(count_naive(0, 7, 1))
print("Fastpow:")
print(count_fastpow(2, 7, 4))
print(count_fastpow(2, 7, 3))
print(count_fastpow(3, 11, 1))
print(count_fastpow(0, 7, 0))
print(count_fastpow(0, 7, 1))
print("Iter:")
print(count_iter(2, 7, 4))
print(count_iter(2, 7, 3))
print(count_iter(3, 11, 1))
print(count_iter(0, 7, 0))
print(count_iter(0, 7, 1))


b_values = [100, 300, 1000, 3000, 10000]
naive_times = []
fastpow_times = []
iter_times = []
for b in b_values:
    start = time.perf_counter()
    count_naive(2, b, 1)
    naive_times.append(time.perf_counter() - start)
    start = time.perf_counter()
    count_fastpow(2, b, 1)
    fastpow_times.append(time.perf_counter() - start)
    start = time.perf_counter()
    count_iter(2, b, 1)
    iter_times.append(time.perf_counter() - start)

plt.loglog(b_values, naive_times, marker="o", label="Naive")
plt.loglog(b_values, fastpow_times, marker="o", label="Fastpow")
plt.loglog(b_values, iter_times, marker="o", label="Iter")
plt.xlabel("b")
plt.ylabel("Время, с")
plt.title("Зависимость времени выполнения от b")
plt.legend()
plt.grid(True)
plt.savefig("time_plot.png")
plt.close()

ratio = naive_times[-1] / iter_times[-1]
print("Разница во времени:", ratio)
prediction = naive_times[-1] * 100
print("Прогноз для b = 100000:", prediction)
print("b:", b_values)
print("Naive:", naive_times)
print("Fastpow:", fastpow_times)
print("Iter:", iter_times)

def slope(times):
    return math.log(times[-1] / times[-3]) / math.log(
        b_values[-1] / b_values[-3]
    )
print("Наклон Naive:", slope(naive_times))
print("Наклон Fastpow:", slope(fastpow_times))
print("Наклон Iter:", slope(iter_times))



print("Изменение c")
print("a", "b", "c", "N", "N(c+1)")
for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            n = count_iter(a, b, c)
            n_new = count_iter(a, b, (c + 1) % b)
            print(a, b, c, n, n_new)


print("Изменение a")
print("a", "b", "c", "N", "N(a-1)", "N(a+1)")
for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            n = count_iter(a, b, c)
            n1 = count_iter((a - 1) % b, b, c)
            n2 = count_iter((a + 1) % b, b, c)
            print(a, b, c, n, n1, n2)


print("Изменение b")
print("a", "b", "c", "N", "N(b-1)", "N(b+1)")
for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            n = count_iter(a, b, c)
            n1 = count_iter(a % (b - 1), b - 1, c % (b - 1))
            n2 = count_iter(a % (b + 1), b + 1, c % (b + 1))
            print(a, b, c, n, n1, n2)

def sensitivity(p, p_new):
    n = count_iter(*p)
    n_new = count_iter(*p_new)
    numerator = abs(n_new - n) / max(n, 1)
    da = abs(p_new[0] - p[0]) / max(abs(p[0]), 1)
    db = abs(p_new[1] - p[1]) / max(abs(p[1]), 1)
    dc = abs(p_new[2] - p[2]) / max(abs(p[2]), 1)
    denominator = max(da, db, dc)
    if denominator == 0:
        return 0
    return numerator / denominator

def condition_number(a, b, c):
    p = (a, b, c)
    neighbors = [
        ((a - 1) % b, b, c),
        ((a + 1) % b, b, c),
        (a, b, (c - 1) % b),
        (a, b, (c + 1) % b),
        (a % (b + 1), b + 1, c % (b + 1))
    ]
    if b > 2:
        neighbors.append((a % (b - 1), b - 1, c % (b - 1)))
    maximum = 0
    for p_new in neighbors:
        s = sensitivity(p, p_new)
        if s > maximum:
            maximum = s
    return maximum

print("Числа обусловленности")
print("a", "b", "c", "N", "kappa")
points = [
    (2, 7, 1),
    (2, 7, 0),
    (2, 7, 4),
    (3, 11, 1),
    (3, 11, 2),
    (3, 13, 0),
    (5, 13, 1),
    (2, 17, 0),
    (3, 17, 9),
    (5, 17, 5)
]
for a, b, c in points:
    print(a, b, c, count_iter(a, b, c), condition_number(a, b, c))

print("Переход от N = 0 к N > 0")

pairs = [
    ((2, 7, 0), (2, 7, 1)),
    ((3, 13, 0), (3, 13, 1)),
    ((2, 17, 0), (2, 16, 0))
]
for p, p_new in pairs:
    print("p =", p)
    print("p_new =", p_new)
    print("N =", count_iter(*p))
    print("N_new =", count_iter(*p_new))
    print("S =", sensitivity(p, p_new))
    print()

print("Мини-исследование")
zero_count = 0
multiple_count = 0
max_kappa = 0
max_point = None
stable_point = None
all_n = []
b_values = []
changed_fractions = []
for b in range(2, 51):
    changed_count = 0
    for a in range(b):
        for c in range(b):
            n = count_iter(a, b, c)
            kappa = condition_number(a, b, c)
            all_n.append(n)
            if n == 0:
                zero_count += 1
            if n >= 2:
                multiple_count += 1
            if kappa > max_kappa:
                max_kappa = kappa
                max_point = (a, b, c)
            if kappa > 0:
                changed_count += 1
            if kappa == 0 and b > 2 and stable_point is None:
                stable_point = (a, b, c)
    b_values.append(b)
    changed_fractions.append(changed_count / (b * b))
print("Количество точек с N = 0:", zero_count)
print("Количество точек с N >= 2:", multiple_count)
print("Максимальное число обусловленности:", max_kappa)
print("Точка максимума:", max_point)
print("Устойчивая точка:", stable_point)

plt.figure()
plt.hist(all_n, bins=range(52), edgecolor="black")
plt.xlabel("Количество решений N")
plt.ylabel("Количество точек")
plt.title("Распределение N")
plt.savefig("histogram.png")
plt.close()

plt.figure()
plt.plot(b_values, changed_fractions)
plt.xlabel("b")
plt.ylabel("Доля изменившихся точек")
plt.title("Чувствительность в зависимости от b")
plt.grid()
plt.savefig("sensitivity_plot.png")
plt.close()

k = 500
def get_y(b):
    values = set()
    for i in range(k):
        y = i * (b - 1) // (k - 1)
        values.add(y)
    return values

def count_sp_naive(a: int, b: int, c: int) -> int:
    count = 0
    for y in get_y(b):
        result = 1
        for i in range(y):
            result = (a * result) % b
        if result == c:
            count += 1
    return count

def count_sp_fastpow(a: int, b: int, c: int) -> int:
    count = 0
    for y in get_y(b):
        result = pow(a, y, b)
        if result == c:
            count += 1
    return count

def count_sp_iter(a: int, b: int, c: int) -> int:
    count = 0
    result = 1
    values = get_y(b)
    for y in range(b):
        if y in values and result == c:
            count += 1
        result = (a * result) % b
    return count

print("Проверка разреженной модели")
print("a", "b", "c", "Naive", "Fastpow", "Iter")
for b in [1000, 10000, 100000]:
    for a, c in [(2, 1), (3, 4), (5, 2)]:
        n1 = count_sp_naive(a, b, c)
        n2 = count_sp_fastpow(a, b, c)
        n3 = count_sp_iter(a, b, c)
        print(a, b, c, n1, n2, n3)

print("Время работы разреженной модели")
print("b", "Naive", "Fastpow", "Iter")
for b in [1000, 100000, 10**7, 10**9, 10**12, 10**15]:
    a = 2
    c = 1
    if b <= 100000:
        start = time.perf_counter()
        count_sp_naive(a, b, c)
        naive_time = time.perf_counter() - start
    else:
        naive_time = "Пропуск"
    start = time.perf_counter()
    count_sp_fastpow(a, b, c)
    fastpow_time = time.perf_counter() - start
    if b <= 10**7:
        start = time.perf_counter()
        count_sp_iter(a, b, c)
        iter_time = time.perf_counter() - start
    else:
        iter_time = "Пропуск"
    print(b, naive_time, fastpow_time, iter_time)


def sensitivity_sp(p, p_new):
    n = count_sp_fastpow(*p)
    n_new = count_sp_fastpow(*p_new)
    numerator = abs(n_new - n) / max(n, 1)
    da = abs(p_new[0] - p[0]) / max(abs(p[0]), 1)
    db = abs(p_new[1] - p[1]) / max(abs(p[1]), 1)
    dc = abs(p_new[2] - p[2]) / max(abs(p[2]), 1)
    denominator = max(da, db, dc)
    if denominator == 0:
        return 0
    return numerator / denominator


def condition_number_sp(a, b, c):
    p = (a, b, c)
    neighbors = [
        ((a - 1) % b, b, c),
        ((a + 1) % b, b, c),
        (a, b, (c - 1) % b),
        (a, b, (c + 1) % b),
        (a % (b + 1), b + 1, c % (b + 1))
    ]
    if b > 2:
        neighbors.append((a % (b - 1), b - 1, c % (b - 1)))
    maximum = 0
    for p_new in neighbors:
        s = sensitivity_sp(p, p_new)
        if s > maximum:
            maximum = s
    return maximum

print("Числа обусловленности разреженной модели")
print("a", "b", "c", "N", "kappa")
for b in [10**6, 10**9, 10**12]:
    a = 2
    c = 1
    print(a, b, c, count_sp_fastpow(a, b, c),
          condition_number_sp(a, b, c))


print("Проверка при b = 10^12 и c = 1")
b = 10**12
c = 1
for a in [0, 1, 2, 3, 5, 10, b - 1]:
    print(a, b, c, count_sp_fastpow(a, b, c))

start = time.perf_counter()
count_sp_iter(2, 10**9, 1)
print("Iter при b = 10^9:", time.perf_counter() - start)