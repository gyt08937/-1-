# hw1_search.py
"""
Бенчмарк: поиск элемента в list vs set vs dict.
Для n = 100, 1_000, 10_000, 100_000 замеряем время 1000 проверок
(худший случай: ищем отсутствующий элемент target = -1).
"""

import timeit
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


NS = [100, 1_000, 10_000, 100_000]
TARGET = -1
NUMBER = 1000
REPEAT = 5


def build_collections(n):
    return {
        "list": list(range(n)),
        "set":  set(range(n)),
        "dict": {i: i for i in range(n)},
    }


def measure(n):

    colls = build_collections(n)
    out = {}
    for name, data in colls.items():

        times = timeit.repeat(
            stmt="TARGET in DATA",
            globals={"TARGET": TARGET, "DATA": data},
            number=NUMBER,
            repeat=REPEAT,
        )
        best = min(times)
        per_check_us = best / NUMBER * 1_000_000
        out[name] = per_check_us
    return out


def main():
    rows = []
    for n in NS:
        r = measure(n)
        rows.append((n, r["list"], r["set"], r["dict"]))
        print(f"n={n:<8d}  list={r['list']:>10.3f} мкс   "
              f"set={r['set']:>8.3f} мкс   "
              f"dict={r['dict']:>8.3f} мкс")

    #  Таблица
    print("\n=== Таблица результатов (мкс на одну проверку) ===")
    header = (f"{'n':>8} | {'list':>10} | {'set':>8} | {'dict':>8} | "
              f"{'list/set':>9} | {'list/dict':>9}")
    print(header)
    print("-" * len(header))
    for n, tl, ts, td in rows:
        print(f"{n:>8d} | {tl:>10.3f} | {ts:>8.3f} | {td:>8.3f} | "
              f"{tl/ts:>9.1f} | {tl/td:>9.1f}")

    #  График
    ns = np.array([r[0] for r in rows])
    t_list = np.array([r[1] for r in rows])
    t_set  = np.array([r[2] for r in rows])
    t_dict = np.array([r[3] for r in rows])

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(ns, t_list, "o-", label="list (O(n), худший случай)", linewidth=2)
    ax.plot(ns, t_set,  "s-", label="set (O(1))",                 linewidth=2)
    ax.plot(ns, t_dict, "^-", label="dict (O(1))",                linewidth=2)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("n — размер коллекции")
    ax.set_ylabel("время одной проверки, мкс")
    ax.set_title("Поиск отсутствующего элемента: list vs set vs dict")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()

    plt.savefig("hw1_search.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # -------- Вывод --------
    print("""
=== Вывод ===
1) list в худшем случае (элемента нет) — O(n): время растёт линейно с n,
   на лог-шкале виден наклон ≈ 1 (на каждом шаге n×10 — время ×10).
2) set и dict — O(1): время практически не зависит от n, линии почти
   горизонтальны. Разница между set и dict микроскопическая: set внутри
   устроен как dict без значений, поэтому асимптотика одинаковая.
3) На n = 100_000 list примерно в 100–1000 раз медленнее set/dict —
   именно поэтому для проверок "есть ли элемент" используют хеш-таблицы.
4) Если искать СУЩЕСТВУЮЩИЙ элемент (target=0), list найдёт его за O(1),
   и разница с set исчезнет. Сложность list — O(n) в ХУДШЕМ случае.
""")


if __name__ == "__main__":
    main()