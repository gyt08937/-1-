
import math, random, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 60

def rel_err(approx, exact):
    exact = mp.mpf(exact)
    approx = mp.mpf(approx)
    if exact == 0:
        return 0.0 if approx == 0 else float("inf")
    return float(abs((approx - exact) / exact))
# Задача 1
def task1():
    print("\n=== Задача 1 ===")
    cases = [
        ("sqrt(x)", 1e-8,
         lambda x: math.sqrt(x),
         lambda x: 1.0 / (2.0 * math.sqrt(x))),
        ("ln(x)", 1.001,
         lambda x: math.log(x),
         lambda x: 1.0 / x),
        ("x-1", 1.000001,
         lambda x: x - 1.0,
         lambda x: 1.0),
        ("sin(x)", math.pi / 2,
         lambda x: math.sin(x),
         lambda x: math.cos(x)),
    ]
    for name, x, f, df in cases:
        cond = abs(x * df(x) / f(x))
        print(f"{name:10s} x={x:<12g} cond={cond:.6g}")

# Задача 2

def task2():
    print("\n=== Задача 2 ===")
    a = 1.0 + 1e-8
    b = 1.0
    da = 1e-9
    f0 = a - b
    f1 = (a + da) - b
    cond_a = abs(a / f0)
    cond_b = abs(b / f0)
    print(f"f(a,b)=a-b={f0:.12e}")
    print(f"cond_a={cond_a:.6g}, cond_b={cond_b:.6g}")
    print(f"delta_f={f1-f0:.12e}, delta_f/da={(f1-f0)/da:.6g}")
    print(f"relative change={(f1-f0)/f0:.6g}, predicted~{cond_a*(da/a):.6g}")

# Задача 3

def task3():
    print("\n=== Задача 3 ===")
    prev = None
    print("eps        shift        ratio_to_prev")
    for eps in [1e-2, 1e-4, 1e-6]:
        # x^2 - 2x + (1-eps) = 0
        shift = math.sqrt(eps)
        ratio = "" if prev is None else f"{shift/prev:.6g}"
        print(f"{eps:<10g} {shift:<12.6g} {ratio}")
        prev = shift


# Задача 4

def task4():
    print("\n=== Задача 4 ===")
    vals = [1e16] + [1.0] * 1_000_000
    naive = 0.0
    for v in vals:
        naive += v
    stable = math.fsum(vals)
    exact = mp.mpf("1e16") + mp.mpf(1_000_000)
    print(f"naive  = {naive:.17g}")
    print(f"fsum   = {stable:.17g}")
    print(f"exact  = {mp.nstr(exact, 30)}")
    print(f"rel_err naive = {rel_err(naive, exact):.3e}")
    print(f"rel_err fsum  = {rel_err(stable, exact):.3e}")

# Задача 5

def task5():
    print("\n=== Задача 5 ===")
    a, c = 1.0, 1.0
    print("b        err_bad      err_good")
    for b in [1e4, 1e8, 1e12]:
        disc = b * b - 4.0 * a * c
        s = math.sqrt(disc)
        bad = (-b + s) / (2.0 * a)
        good = 2.0 * c / (-b - s)
        exact = (-mp.mpf(b) + mp.sqrt(mp.mpf(b)**2 - 4*mp.mpf(a)*mp.mpf(c))) / (2*mp.mpf(a))
        print(f"{b:<8g} {rel_err(bad, exact):<12.3e} {rel_err(good, exact):.3e}")

# Задача 6

def task6():
    print("\n=== Задача 6 ===")
    xs = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    eb, eg = [], []
    print("x          err_bad      err_good")
    for x in xs:
        exact = (mp.mpf(1) - mp.cos(mp.mpf(x))) / (mp.mpf(x)**2)
        bad = (1.0 - math.cos(x)) / (x * x)
        good = 2.0 * math.sin(x / 2.0)**2 / (x * x)
        eb.append(rel_err(bad, exact))
        eg.append(rel_err(good, exact))
        print(f"{x:<10g} {eb[-1]:<12.3e} {eg[-1]:.3e}")
    plt.figure()
    plt.loglog(xs, np.maximum(eb, 1e-300), "o-", label="bad")
    plt.loglog(xs, np.maximum(eg, 1e-300), "s-", label="good")
    plt.gca().invert_xaxis()
    plt.xlabel("x"); plt.ylabel("relative error"); plt.legend(); plt.grid(True)
    plt.savefig("task6.png", dpi=150); plt.close()


# Задача 7

def task7():
    print("\n=== Задача 7 ===")
    xs = [1e4, 1e6, 1e12, 1e14, 1e16]
    eb, eg = [], []
    print("x          err_bad      err_good")
    for x in xs:
        exact = mp.sqrt(mp.mpf(x) + 1) - mp.sqrt(mp.mpf(x))
        bad = math.sqrt(x + 1.0) - math.sqrt(x)
        good = 1.0 / (math.sqrt(x + 1.0) + math.sqrt(x))
        eb.append(rel_err(bad, exact))
        eg.append(rel_err(good, exact))s
        print(f"{x:<10g} {eb[-1]:<12.3e} {eg[-1]:.3e}")
    plt.figure()
    plt.loglog(xs, np.maximum(eb, 1e-300), "o-", label="bad")
    plt.loglog(xs, np.maximum(eg, 1e-300), "s-", label="good")
    plt.xlabel("x"); plt.ylabel("relative error"); plt.legend(); plt.grid(True)
    plt.savefig("task7.png", dpi=150); plt.close()

# Задача 8

def task8():
    print("\n=== Задача 8 ===")
    xs = [1e-2, 1e-8, 1e-12, 1e-16]
    print("x          err_bad      err_good")
    for x in xs:
        exact = mp.log(1 + mp.mpf(x))
        bad = math.log(1.0 + x)
        good = math.log1p(x)          # в задании опечатка math.log(p)
        print(f"{x:<10g} {rel_err(bad, exact):<12.3e} {rel_err(good, exact):.3e}")

# Задача 9

def task9():
    print("\n=== Задача 9 ===")
    ns = [10**5, 10**6, 10**7]
    err_naive, err_sum, err_fsum = [], [], []
    print("n          naive        sum(arr)     fsum")
    for n in ns:
        naive = 0.0
        for k in range(1, n + 1):
            naive += 1.0 / k
        arr = 1.0 / np.arange(1, n + 1, dtype=np.float64)
        s_sum = sum(arr)
        s_fsum = math.fsum(arr)
        try:
            exact = mp.harmonic(n)
        except AttributeError:
            exact = mp.nsum(lambda k: mp.mpf(1) / k, [1, n])
        e1 = rel_err(naive, exact)
        e2 = rel_err(s_sum, exact)
        e3 = rel_err(s_fsum, exact)
        err_naive.append(e1); err_sum.append(e2); err_fsum.append(e3)
        print(f"{n:<10d} {e1:<12.3e} {e2:<12.3e} {e3:.3e}")
    plt.figure()
    plt.loglog(ns, np.maximum(err_naive, 1e-300), "o-", label="naive")
    plt.loglog(ns, np.maximum(err_sum, 1e-300), "s-", label="sum(arr)")
    plt.loglog(ns, np.maximum(err_fsum, 1e-300), "^-", label="fsum")
    plt.xlabel("n"); plt.ylabel("relative error"); plt.legend(); plt.grid(True)
    plt.savefig("task9.png", dpi=150); plt.close()

# Задача 10

def task10():
    print("\n=== Задача 10 ===")
    print("x          bad64        bad32        good64")
    for x in [1e-4, 1e-6, 1e-8]:
        exact = (mp.mpf(1) - mp.cos(mp.mpf(x))) / (mp.mpf(x)**2)
        bad64 = (1.0 - math.cos(x)) / (x*x)
        xf = np.float32(x)
        bad32 = (np.float32(1.0) - np.cos(xf)) / (xf * xf)
        good64 = 2.0 * math.sin(x/2.0)**2 / (x*x)
        print(f"{x:<10g} {rel_err(bad64, exact):<12.3e} "
              f"{rel_err(float(bad32), exact):<12.3e} {rel_err(good64, exact):.3e}")


# Задача 11

def task11():
    print("\n=== Задача 11 ===")
    x = 1e16
    bad1 = math.sqrt(x + 1.0) - math.sqrt(x)
    bad2 = math.pow(x + 1.0, 0.5) - math.pow(x, 0.5)
    exact = mp.sqrt(mp.mpf(x) + 1) - mp.sqrt(mp.mpf(x))
    print(f"bad1={bad1!r}, bad2={bad2!r}, bad1==bad2 -> {bad1 == bad2}")
    print(f"exact={mp.nstr(exact, 30)}")
    print(f"rel_err bad1={rel_err(bad1, exact):.3e}, bad2={rel_err(bad2, exact):.3e}")

# Задача 12

def task12():
    print("\n=== Задача 12 ===")
    xs = np.logspace(2, 16, 9)
    errs = []
    for x in xs:
        exact = mp.sqrt(mp.mpf(x) + 1) - mp.sqrt(mp.mpf(x))
        bad = math.sqrt(x + 1.0) - math.sqrt(x)
        errs.append(rel_err(bad, exact))
    coef = np.polyfit(np.log10(xs), np.log10(np.maximum(errs, 1e-300)), 1)
    print(f"slope={coef[0]:.3f}, intercept={coef[1]:.3f}")
    plt.figure()
    plt.loglog(xs, np.maximum(errs, 1e-300), "o-")
    plt.xlabel("x"); plt.ylabel("relative error bad"); plt.grid(True)
    plt.savefig("task12.png", dpi=150); plt.close()


# Задача 13

def task13():
    print("\n=== Задача 13 ===")
    print("Python:", sys.version.replace("\n", " "))
    print("numpy:", np.__version__)

    def run_seed(seed):
        random.seed(seed)
        a = [random.random() for _ in range(100_000)]
        rng = np.random.default_rng(seed)
        b = rng.random(100_000)
        return a, b

    a1, b1 = run_seed(42)
    a2, b2 = run_seed(42)
    print("same Python random seed=42:", a1 == a2)
    print("same numpy seed=42:", np.array_equal(b1, b2))

    for name, arr in [("python", a1), ("numpy", b1)]:
        s1 = sum(arr)
        s2 = math.fsum(arr)
        s3 = float(np.sum(arr))
        print(f"{name}: sum={s1:.17g}, fsum={s2:.17g}, np.sum={s3:.17g}")

    a43, b43 = run_seed(43)
    print("seed=43 python sum/fsum/np.sum:",
          sum(a43), math.fsum(a43), float(np.sum(a43)))
    print("seed=43 numpy  sum/fsum/np.sum:",
          sum(b43), math.fsum(b43), float(np.sum(b43)))


# Задача 14

def task14():
    print("\n=== Задача 14 ===")
    cases = {
        "big": [1e300] * 10,
        "small": [1e-300] * 10,
        "zero": [0.0] * 10,
        "denorm": [1e-320] * 10,
        "inf": [1.0, float("inf"), 2.0],
        "nan": [1.0, float("nan"), 2.0],
    }
    for name, vals in cases.items():
        for method in ["sum", "fsum"]:
            try:
                if method == "sum":
                    res = sum(vals)
                else:
                    res = math.fsum(vals)
            except Exception as e:
                res = f"{type(e).__name__}: {e}"
            print(f"{name:7s} {method:4s} -> {res}")


# Задача 15

def task15():
    print("\n=== Задача 15: полный эксперимент для sqrt(x+1)-sqrt(x) ===")
    xs = np.logspace(2, 16, 9)
    print("x          bad          good         exact        err_bad    err_good")
    eb, eg = [], []
    for x in xs:
        exact = mp.sqrt(mp.mpf(x) + 1) - mp.sqrt(mp.mpf(x))
        bad = math.sqrt(x + 1.0) - math.sqrt(x)
        good = 1.0 / (math.sqrt(x + 1.0) + math.sqrt(x))
        e1 = rel_err(bad, exact)
        e2 = rel_err(good, exact)
        eb.append(e1); eg.append(e2)
        print(f"{x:<10.3g} {bad:<12.3e} {good:<12.3e} "
              f"{mp.nstr(exact, 12):<12s} {e1:<10.3e} {e2:.3e}")
    plt.figure()
    plt.loglog(xs, np.maximum(eb, 1e-300), "o-", label="bad")
    plt.loglog(xs, np.maximum(eg, 1e-300), "s-", label="good")
    plt.xlabel("x"); plt.ylabel("relative error"); plt.legend(); plt.grid(True)
    plt.savefig("task15.png", dpi=150); plt.close()

if __name__ == "__main__":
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
    task11()
    task12()
    task13()
    task14()
    task15()