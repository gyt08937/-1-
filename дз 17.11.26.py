import time
import sys
import math
import numpy as np

def measure(fn, repeat=3):
    best = float("inf")
    result = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        result = fn()
        t1 = time.perf_counter()
        best = min(best, t1 - t0)
    return result, best


def header(title):
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)



def task1():
    header("Задача 1. Сумма массива: цикл vs a.sum()")
    rng = np.random.default_rng(42)
    print(f"{'n':>10} | {'loop, ms':>10} | {'numpy, ms':>10} | {'speedup':>8} | {'|diff|':>10}")
    print("-" * 66)
    for n in [10**5, 10**6, 10**7]:
        a = rng.normal(size=n)

        def loop():
            s = 0.0
            for x in a:
                s += x
            return s

        def nps():
            return a.sum()

        repeat = 2 if n >= 10**7 else 3
        r_l, t_l = measure(loop, repeat=repeat)
        r_n, t_n = measure(nps, repeat=3)
        print(f"{n:>10} | {t_l*1000:>10.2f} | {t_n*1000:>10.2f} | "
              f"{t_l/t_n:>7.1f}x | {abs(r_l-r_n):>10.2e}")

    print("\nВывод: ускорение ~50–100x и слабо растёт с n: NumPy суммирует в C с SIMD,")
    print("а цикл Python платит за интерпретатор на каждом элементе. Уже при n=1e5")
    print("разница заметна (>10x), при n=1e7 выигрыш абсолютный — секунды.")



def task2():
    header("Задача 2. Среднее и std: формула «в лоб» vs a.mean()/a.std()")
    rng = np.random.default_rng(42)
    n = 10**6
    a = rng.normal(size=n)

    def loop():
        s = 0.0
        s2 = 0.0
        for x in a:
            s += x
            s2 += x * x
        mean = s / n
        var = s2 / n - mean * mean
        return mean, math.sqrt(var)

    def nps():
        return a.mean(), a.std()

    (ml, sl), t_l = measure(loop, repeat=3)
    (mn, sn), t_n = measure(nps, repeat=3)

    print(f"loop:  mean={ml:.15f}, std={sl:.15f}, time={t_l*1000:.1f} ms")
    print(f"numpy: mean={mn:.15f}, std={sn:.15f}, time={t_n*1000:.1f} ms")
    print(f"|Δmean| = {abs(ml-mn):.2e},  |Δstd| = {abs(sl-sn):.2e}")
    print(f"ускорение: {t_l/t_n:.1f}x")
    print("\nВывод: для mean результаты совпадают в пределах ~1e-14 (разница — порядок")
    print("накопления округлений). Для std формула E[X^2]-E[X]^2 теоретически может")
    print("терять точность при малой дисперсии (катастрофическое сокращение); здесь")
    print("std≈1, поэтому расхождение ~1e-14, но в общем случае это ловушка. NumPy")
    print("ускорение — десятки раз и std считается устойчивее.")


def task3():
    header("Задача 3. y = sin(x) + x^2: цикл с math.sin vs NumPy")
    rng = np.random.default_rng(42)
    a = rng.normal(size=10**6)

    def loop():
        out = [0.0] * len(a)
        for i, x in enumerate(a):
            out[i] = math.sin(x) + x * x
        return out

    def nps():
        return np.sin(a) + a * a

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    diff = np.max(np.abs(np.asarray(r_l) - np.asarray(r_n)))
    print(f"loop:  {t_l*1000:.1f} ms")
    print(f"numpy: {t_n*1000:.1f} ms")
    print(f"ускорение: {t_l/t_n:.1f}x,  max|Δ| = {diff:.2e}")
    print("\nВывод: NumPy вызывает sin для всего массива одной командой (SIMD в C),")
    print("ускорение десятки раз. Код короче и читается как формула; math.sin для")
    print("массива и близко не даёт такой простоты.")



def task4():
    header("Задача 4. Clipping в [0,1]: if/elif vs np.clip")
    rng = np.random.default_rng(42)
    a = rng.normal(size=10**6)

    def loop():
        out = [0.0] * len(a)
        for i, x in enumerate(a):
            if x < 0.0:
                out[i] = 0.0
            elif x > 1.0:
                out[i] = 1.0
            else:
                out[i] = x
        return out

    def nps():
        return np.clip(a, 0.0, 1.0)

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    n_neg = int((a < 0).sum())
    n_gt1 = int((a > 1).sum())
    print(f"loop:  {t_l*1000:.1f} ms")
    print(f"numpy: {t_n*1000:.1f} ms")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {np.allclose(r_l, r_n)}")
    print(f"изменено: {n_neg + n_gt1} элементов ({n_neg} < 0, {n_gt1} > 1)")
    print("\nВывод: np.clip — одна функция вместо ветвлений, десятки раз быстрее.")
    print("Побочная статистика через булевы маски (a<0).sum() — бесплатно и без цикла.")


def task5():
    header("Задача 5. Сумма по строкам (n=1e5, 10 столбцов)")
    rng = np.random.default_rng(42)
    n = 10**5
    m = rng.normal(size=(n, 10))

    def loop():
        res = [0.0] * n
        for i in range(n):
            s = 0.0
            for j in range(10):
                s += m[i, j]
            res[i] = s
        return res

    def nps():
        return m.sum(axis=1)

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    print(f"loop:  {t_l*1000:.1f} ms,  SLOC ~8")
    print(f"numpy: {t_n*1000:.1f} ms,  SLOC = 1")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {np.allclose(r_l, r_n)}")
    print("\nВывод: m.sum(axis=1) — одна строка вместо двух циклов, быстрее в десятки")
    print("раз и читается буквально: «сумма по оси 1».")



def task6():
    header("Задача 6. Центрирование по столбцам: цикл vs broadcasting")
    rng = np.random.default_rng(42)
    n = 10**5
    m = rng.normal(size=(n, 10))

    def loop():
        means = [0.0] * 10
        for j in range(10):
            s = 0.0
            for i in range(n):
                s += m[i, j]
            means[j] = s / n
        out = [[0.0] * 10 for _ in range(n)]
        for i in range(n):
            for j in range(10):
                out[i][j] = m[i, j] - means[j]
        return out

    def nps():                           # SLOC = 1
        return m - m.mean(axis=0)

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    print(f"loop:  {t_l*1000:.1f} ms,  SLOC ~13")
    print(f"numpy: {t_n*1000:.1f} ms,  SLOC = 1")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {np.allclose(r_l, r_n)}")
    print("\nВывод: m - m.mean(axis=0) — это и есть центрирование через broadcasting:")
    print("форма (10,) «растягивается» до (n,10). Одна строка вместо двух циклов,"
          " ускорение десятки раз.")


def task7():
    header("Задача 7. max и argmax: цикл vs a.max()/a.argmax()")
    rng = np.random.default_rng(42)
    a = rng.normal(size=10**6)

    def loop():
        mv = a[0]
        mi = 0
        for i in range(1, len(a)):
            if a[i] > mv:
                mv = a[i]
                mi = i
        return float(mv), mi

    def nps():
        return float(a.max()), int(a.argmax())

    (ml, il), t_l = measure(loop, repeat=3)
    (mn, inn), t_n = measure(nps, repeat=3)
    print(f"loop:  max={ml:.6f}, idx={il}, time={t_l*1000:.1f} ms")
    print(f"numpy: max={mn:.6f}, idx={inn}, time={t_n*1000:.1f} ms")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {(ml, il) == (mn, inn)}")
    print("\nВывод: NumPy делает два прохода (max, argmax), но каждый — в C/SIMD,"
          " суммарно всё равно десятки раз быстрее одного цикла Python.")


def task8():
    header("Задача 8. Фильтрация x > 0: list-comp vs булева маска (время и память)")
    rng = np.random.default_rng(42)
    a = rng.normal(size=10**6)

    def loop():
        return [x for x in a if x > 0]

    def nps():
        return a[a > 0]

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)

    mem_list = sys.getsizeof(r_l) + sum(sys.getsizeof(x) for x in r_l)
    mem_np = r_n.nbytes

    print(f"loop:  {t_l*1000:.1f} ms, len={len(r_l)}, mem ~ {mem_list/1024/1024:.1f} MB")
    print(f"numpy: {t_n*1000:.1f} ms, len={len(r_n)}, mem ~ {mem_np/1024/1024:.1f} MB")
    print(f"ускорение: {t_l/t_n:.1f}x,  память: список в {mem_list/mem_np:.1f}x тяжелее")
    print("\nВывод: NumPy-выборка быстрее в десятки раз и в разы компактнее: список")
    print("хранит по float-объекту на элемент, массив — плотный буфер float64.")



def task9():
    header("Задача 9. Замена отрицательных на |x| in-place")
    rng = np.random.default_rng(42)
    a0 = rng.normal(size=10**6)

    def loop():
        a = a0.copy()
        for i in range(len(a)):
            if a[i] < 0:
                a[i] = -a[i]
        return a

    def nps():
        a = a0.copy()
        a[a < 0] *= -1
        return a

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    print(f"loop:  {t_l*1000:.1f} ms")
    print(f"numpy: {t_n*1000:.1f} ms")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {np.allclose(r_l, r_n)}")
    print("\nВывод: a[a<0] *= -1 — булева маска плюс операция по месту. Быстрее в")
    print("десятки раз и читается почти как формула. Альтернатива np.abs(a, out=a)")


def task10():
    header("Задача 10. Комбинированная маска -1 < x < 1")
    rng = np.random.default_rng(42)
    a = rng.normal(size=10**6)

    def loop():
        return [x for x in a if -1 < x < 1]

    def nps():
        return a[(a > -1) & (a < 1)]

    r_l, t_l = measure(loop, repeat=3)
    r_n, t_n = measure(nps, repeat=3)
    print(f"loop:  {t_l*1000:.1f} ms, len={len(r_l)}")
    print(f"numpy: {t_n*1000:.1f} ms, len={len(r_n)}")
    print(f"ускорение: {t_l/t_n:.1f}x,  совпадение: {np.allclose(r_l, r_n)}")
    print("\nВывод: в Python запись -1 < x < 1 элегантна; в NumPy её эквивалент —")
    print("(a > -1) & (a < 1) со скобками. Без скобок (a > -1 & a < 1) приоритет &")
    print("вычислит не то, получите ValueError или мусор. Ускорение — десятки раз.")



def main():
    task1()
    task2()
    task3()
    task4()
    task5()
    task6()
    task7()
    task8()
    task9()
    task10()


if __name__ == "__main__":
    main()