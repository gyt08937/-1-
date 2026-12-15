
import math
from decimal import Decimal, getcontext
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

getcontext().prec = 28

def rel_err(approx, exact):
    if exact == 0:
        return float("inf")
    return abs(approx - exact) / abs(exact)

def sep(t):
    print(t)

#  Задача 1
sep("Задача 1")
pairs = [
    ("x=3.14, x*=pi", 3.14, math.pi),
    ("x=2.718, x*=e", 2.718, math.e),
    ("x=9.8, x*=9.81", 9.8, 9.81),
    ("x=0.333, x*=1/3", 0.333, 1/3),
]
for name, x, exact in pairs:
    dx = abs(x - exact)
    print(f"{name:20s} Δx={dx:.12g}, δx={100*rel_err(x, exact):.6g}%")

#  Задача 2
sep("Задача 2")
for name, x, exact in [("мост", 1247.0, 1250.0), ("болт", 9.7, 10.0)]:
    dx = abs(x - exact)
    print(f"{name}: Δ={dx}, δ={100*dx/abs(exact):.6g}%")

#  Задача 3
sep("Задача 3")
print("relative_error(3.14, math.pi) =", rel_err(3.14, math.pi))
print("relative_error(2.718, math.e) =", rel_err(2.718, math.e))
print("relative_error(9.8, 9.81) =", rel_err(9.8, 9.81))
print("relative_error(0.333, 1/3) =", rel_err(0.333, 1/3))
print("relative_error(1, 0) =", rel_err(1, 0))

#  Задача 4
sep("Задача 4")
x = 47.3
delta = 0.001
lo = x / (1 + delta)
hi = x / (1 - delta)
print(f"x* ∈ [{lo:.6f}, {hi:.6f}] ≈ [{lo:.4g}, {hi:.4g}]")

#  Задача 5
sep("Задача 5")
print("|T|*0.005 <= 0.3  =>  |T| <= 60 °C")
print("При |T| <= 60 °C датчик B не хуже A; при |T| > 60 °C точнее A.")

#  Задача 6
sep("Задача 6")
numbers = ["0.004520", "1200", "1.200", "10.03", "0.03050", "250000"]
for s in numbers:
    print(s)
print("""
0.004520 -> 4 значащие цифры: 4.520e-3
1200     -> без экспоненты неоднозначно: 2 или 4; писать 1.2e3 / 1.200e3
1.200    -> 4 значащие цифры: 1.200e0
10.03    -> 4 значащие цифры: 1.003e1
0.03050  -> 4 значащие цифры: 3.050e-2
250000   -> неоднозначно: 2 или 6; писать 2.5e5 / 2.50000e5
""")

#  Задача 7
sep("Задача 7")
x = 4.738291
Delta = 0.02
print(f"x = {x} ± {Delta}")
print("Округляем до сотых: 4.74 ± 0.02; осталось 3 значащие цифры.")
print("Запись 4.738291 ± 0.02 ложна: она заявляет точность 1e-6 при ошибке 0.02.")

#  Задача 8
sep("Задача 8")
vals = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
print("round:", [round(v) for v in vals])
print("banker's: ties to even; школьное 'вверх' неверно для отрицательных/чётных.")
rng = np.random.default_rng(0)
ties = np.arange(10) + 0.5
arr = rng.choice(ties, size=1_000_000)
bank = np.round(arr).sum()
up = np.floor(arr + 0.5).sum()
print("banker sum =", bank, "half-up sum =", up, "shift =", up - bank)
print("Средний сдвиг ≈ 0.5 на число; на 1e6 чисел ≈ 5e5.")

#  Задача 9
sep("Задача 9")
terms = [1.0 / k for k in range(1, 101)]
s_plain = sum(terms)
s_rounded = sum(round(1.0 / k, 3) for k in range(1, 101))
s_exact = math.fsum(terms)
print("plain   =", s_plain, " Δ=", abs(s_plain - s_exact), " δ=", rel_err(s_plain, s_exact))
print("rounded =", s_rounded, " Δ=", abs(s_rounded - s_exact), " δ=", rel_err(s_rounded, s_exact))
print("fsum    =", s_exact)

# Задача 10
sep("Задача 10")
s = 0.1 + 0.2
print("0.1+0.2 =", repr(s))
print("s == 0.3:", s == 0.3)
print("math.isclose:", math.isclose(s, 0.3))
print("Δ =", abs(s - 0.3), " δ =", rel_err(s, 0.3))

# Задача 11
sep("Задача 11")
a = 1.0 + 1e-15
b = 1.0
res = a - b
print("(1+1e-15)-1 =", repr(res), " ожидалось 1e-15")
print("δ =", rel_err(res, 1e-15))
# квадратное уравнение
a, b, c = 1.0, 1e8, 1.0
disc = b*b - 4*a*c
bad = (-b + math.sqrt(disc)) / (2*a)
good = 2*c / (-b - math.sqrt(disc))
print("bad  x2 =", bad)
print("good x2 =", good)

#  Задача 12
sep("Задача 12")
arr = np.full(1_000_000, 0.1)   # эталон 1e5
exact = 1e5
total = 0.0
for v in arr:
    total += v
s_sum = sum(arr)
s_fsum = math.fsum(arr)
for name, val in [("loop", total), ("sum", s_sum), ("fsum", s_fsum)]:
    print(f"{name:5s}: {val!r}, Δ={abs(val-exact):.3e}, δ={rel_err(val, exact):.3e}")

#  Задача 13
sep("Задача 13")
small = np.full(500_000, 1e-10)
big = np.full(500_000, 1e6)
arr_small_first = np.concatenate([small, big])
arr_big_first = np.concatenate([big, small])
s1 = arr_small_first.sum()
s2 = arr_big_first.sum()
s_exact = math.fsum(arr_small_first)
print("small first:", s1)
print("big first  :", s2)
print("fsum       :", s_exact)
print("Δ small first:", abs(s1 - s_exact), " Δ big first:", abs(s2 - s_exact))

#  Задача 14
sep("Задача 14")
x = 1.0
exact = math.exp(10000 * math.log(1.0001))
errs = []
thresholds = [1e-9, 1e-6, 1e-3]
first = {t: None for t in thresholds}
for i in range(1, 10001):
    x *= 1.0001
    e = abs(x - exact) / abs(exact)
    errs.append(e)
    for t in thresholds:
        if first[t] is None and e > t:
            first[t] = i
print("x =", x, " exact =", exact, " final δ =", abs(x-exact)/exact)
print("первые шаги превышения:", first)
plt.figure()
plt.semilogy(range(1, 10001), np.maximum(errs, 1e-300))
plt.xlabel("step"); plt.ylabel("relative error"); plt.grid(True)
plt.savefig("task14.png", dpi=150); plt.close()

#  Задача 15
sep("Задача 15")
total = 0.0
for _ in range(1_000_000):
    total += 0.01
print("float total =", repr(total))

D = Decimal("0")
for _ in range(1_000_000):
    D += Decimal("0.01")
print("Decimal total =", D)

cents = 0
for _ in range(1_000_000):
    cents += 1
print("integer cents =", cents, "руб. =", cents / 100)

#  Задача 16
sep("Задача 16")
rng = np.random.default_rng(0)
arr = rng.random(100_000)
loop = 0.0
for v in arr:
    loop += v
m_loop = loop / len(arr)
m_sum = sum(arr) / len(arr)
m_fsum = math.fsum(arr) / len(arr)
m_np = arr.mean()
eps = np.finfo(float).eps
print("mean loop :", m_loop)
print("mean sum  :", m_sum)
print("mean fsum :", m_fsum)
print("mean numpy:", m_np)
for name, val in [("loop", m_loop), ("sum", m_sum), ("numpy", m_np)]:
    print(f"{name:5s} |val-fsum|/eps = {abs(val-m_fsum)/eps:.3e}")