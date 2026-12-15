import numpy as np

np.set_printoptions(precision=6, suppress=True, linewidth=110)


def sep(title):
    print(title)

# Задача 1

sep("Задача 1. Инвентаризация массива")
a = np.arange(60).reshape(3, 4, 5)
print(f"shape       : {a.shape}")
print(f"ndim        : {a.ndim}")
print(f"size        : {a.size}")
print(f"dtype       : {a.dtype}")
print(f"strides     : {a.strides}")
print(f"C_CONTIGUOUS: {a.flags['C_CONTIGUOUS']}")
print("""
Объяснение:
strides = (160, 40, 8) — число байт, на которое нужно сдвинуться в памяти,
чтобы перейти к следующему элементу вдоль данной оси. dtype=int64 → 1 элемент
= 8 байт. Для формы (3,4,5): ось 0 → 4*5*8=160, ось 1 → 5*8=40, ось 2 → 8.
size = 60 = 3*4*5 — общее число элементов.
""")

# Задача 2

sep("Задача 2. int vs float — тихая ловушка")
a = np.array([1, 2, 3, 4])
print("a            =", a, " dtype:", a.dtype)
print("a / 2        =", a / 2, " dtype:", (a / 2).dtype)
print("a // 2       =", a // 2, " dtype:", (a // 2).dtype)
print("a / 2.0      =", a / 2.0, " dtype:", (a / 2.0).dtype)
print("a.dtype      =", a.dtype)
print("(a/2).dtype  =", (a / 2).dtype)
print("(a//2).dtype =", (a // 2).dtype)

b = np.array([1, 2, 3], dtype=np.int8)
print("\nb =", b, "dtype:", b.dtype, "max int8 =", np.iinfo(np.int8).max)
try:
    res = b + 127
    print("b + 127 =", res, " dtype:", res.dtype)
except Exception as e:
    print("b + 127 -> исключение:", type(e).__name__, e)

print("""
Объяснение:
- a / 2: true division всегда даёт float (float64), сам a не меняется —
  операция создаёт новый массив.
- a // 2: floor division сохраняет целочисленный dtype (int64).
- b + 127: int8 переполняется (max=127). 1+127=128→-128, 2+127=129→-127,
  3+127=130→-126. NumPy НЕ падает при переполнении — просто заворачивает
  (в новых версиях может быть RuntimeWarning). Это классическая ловушка:
  dtype не повышается автоматически. Решение: b.astype(np.int16) + 127.
""")

# Задача 3

sep("Задача 3. float32 vs float64 — реальная точность")
e32 = float(np.float32(0.1)) - 0.1
e64 = float(np.float64(0.1)) - 0.1
print("float(np.float32(0.1)) - 0.1 =", repr(e32))
print("  :.20e                    =", f"{e32:.20e}")
print("float(np.float64(0.1)) - 0.1 =", repr(e64))
print("  :.20e                    =", f"{e64:.20e}")
eps32 = np.finfo(np.float32).eps
eps64 = np.finfo(np.float64).eps
print("eps float32 =", eps32)
print("eps float64 =", eps64)
print("eps64/eps32 =", eps64 / eps32)
print("|e32|/eps32 =", abs(e32) / eps32)
print("|e64|/eps64 =", abs(e64) / eps64)
print("""
Вывод:
float32 даёт ошибку ~1.49e-9, float64 — 0 (0.1 в Python уже float64).
В терминах машинной точности eps32/eps64 ≈ 1.19e-7 / 2.22e-16 ≈ 5.4e8.
float32 допустим там, где хватает ~7 значащих цифр: графика, ML-инференс,
обработка изображений. Недопустим в численных методах с накоплением
ошибки (суммирование, итерации, СЛАУ, интегрирование) — нужен float64.
""")

# Задача 4

sep("Задача 4. Явный dtype при создании")
arrs = {
    "zeros float64": np.zeros((2, 3), dtype=np.float64),
    "zeros float32": np.zeros((2, 3), dtype=np.float32),
    "ones  int16  ": np.ones((2, 3), dtype=np.int16),
    "full  uint8  ": np.full((2, 3), 7, dtype=np.uint8),
}
for name, arr in arrs.items():
    print(f"{name}: dtype={arr.dtype}, nbytes={arr.nbytes}")

big64 = np.zeros((1000, 1000), dtype=np.float64)
big32 = np.zeros((1000, 1000), dtype=np.float32)
print(f"\n(1000,1000) float64: {big64.nbytes/1024**2:.2f} МБ")
print(f"(1000,1000) float32: {big32.nbytes/1024**2:.2f} МБ")
print(f"экономия: {(big64.nbytes - big32.nbytes)/1024**2:.2f} МБ")
print("""
Компромисс: float32 вдвое меньше памяти и быстрее, но ~7 значащих цифр
вместо ~16. Для хранения/передачи/ML часто оправдан, для точных
расчётов — нет.
""")

# Задача 5

sep("Задача 5. Цепочка reshape")
a = np.arange(24)
print("start:", a.shape)
for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    a = a.reshape(shape)
    ok = np.array_equal(np.arange(24), a.ravel())
    print(f"shape={a.shape}, equal_to_original={ok}")
print("""
reshape обычно не копирует данные: возвращает view с новыми strides, если
массив C-непрерывен (или F-непрерывен при order='F'). Копия вынуждена,
когда данные нельзя представить новыми strides без переупаковки —
например, для не-C-непрерывного массива (после .T или среза с шагом)
при запросе C-порядка.
""")

# Задача 6

sep("Задача 6. flatten vs ravel — копия или view")
M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()
print("f = M.flatten(): f.base is None ->", f.base is None)
print("r = M.ravel() : r.base is not None ->", r.base is not None)
print("np.shares_memory(M, f) ->", np.shares_memory(M, f))
print("np.shares_memory(M, r) ->", np.shares_memory(M, r))

f[0] = 999
print("\nПосле f[0]=999: M[0,0] =", M[0, 0], "(изменился? ->", M[0, 0] == 999, ")")
r[1] = 888
print("После r[1]=888: M[0,1] =", M[0, 1], "(изменился? ->", M[0, 1] == 888, ")")
print("""
Вывод:
ravel() возвращает view (если возможно) → изменение r меняет M.
flatten() всегда возвращает копию → изменение f не трогает M.
ravel — когда нужна экономия памяти/осознанная работа с view;
flatten — когда нужна независимая копия.
""")

# Задача 7

sep("Задача 7. newaxis, squeeze, транспонирование")
v = np.arange(5)
print("v          =", v, "shape", v.shape)
print("v[:, None] =", v[:, None].shape, " (столбец)")
print("v[None, :] =", v[None, :].shape, " (строка)")
print("squeeze(v[:,None]) =", np.squeeze(v[:, None]).shape)
A6 = np.arange(6).reshape(2, 3)
print("A6.T =\n", A6.T, " shape", A6.T.shape)
outer = v[:, None] + v[None, :]
print("v[:,None] + v[None,:] shape =", outer.shape)
print("outer =\n", outer)
print("""
- v[:, None]: добавляет ось → (5,1), столбец.
- v[None, :]: добавляет ось спереди → (1,5), строка.
- squeeze убирает оси длины 1 → (5,).
- .T транспонирует (2,3) → (3,2).
- v[:,None] + v[None,:]: broadcasting (5,1)+(1,5) → (5,5) — таблица сумм.
""")

# Задача 8

sep("Задача 8. Транспонирование без копии")
A = np.arange(6).reshape(2, 3)
B = A.T
print("A =\n", A)
print("B = A.T =\n", B)
print("B.base is not None ->", B.base is not None)
print("np.shares_memory(A, B) ->", np.shares_memory(A, B))
print("A.strides =", A.strides, " B.strides =", B.strides)
B[0, 1] = 999
print("После B[0,1]=999: A[1,0] =", A[1, 0], "(изменился? ->", A[1, 0] == 999, ")")
print("""
.T — view: данные не копируются, просто меняются местами strides и shape.
Поэтому изменение B меняет A. Транспонирование — чисто «метаданные»
(strides/shape), без перестановки байтов в памяти.
""")

# Задача 9

sep("Задача 9. Поэлементно vs матричное")
A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)
print("A =\n", A, " shape", A.shape)
print("B =\n", B, " shape", B.shape)
print("A @ B =\n", A @ B, " shape", (A @ B).shape)
print("A.T @ B.T =\n", A.T @ B.T, " shape", (A.T @ B.T).shape)
print("A * A =\n", A * A, " shape", (A * A).shape)
try:
    _ = A * B
    print("A * B =", _)
except Exception as e:
    print("A * B -> ошибка:", type(e).__name__, e)

D = np.diag([1, 2, 3])
print("\nПример, где * и @ совпадают (диагональная матрица):")
print("D * D =\n", D * D)
print("D @ D =\n", D @ D)
print("""
* — поэлементное умножение с broadcasting (формы должны быть broadcastable).
@ — матричное произведение (внутренние размерности совпадают).
A*B даёт ошибку: (2,3) и (3,2) не broadcastable по последней оси (3 vs 2).
Для диагональной D: D*D = D@D = diag(d_i^2).
""")

# Задача 10

sep("Задача 10. axis=0 vs axis=1")
M = np.arange(12).reshape(3, 4)
print("M =\n", M)
print("sum(axis=0)   =", M.sum(axis=0), "  (по столбцам, форма", M.sum(axis=0).shape, ")")
print("sum(axis=1)   =", M.sum(axis=1), "  (по строкам, форма", M.sum(axis=1).shape, ")")
print("mean(axis=0)  =", M.mean(axis=0))
print("mean(axis=1)  =", M.mean(axis=1))
print("argmax(axis=0)=", M.argmax(axis=0))
print("argmax(axis=1)=", M.argmax(axis=1))
print("""
axis=0 «сворачивает» строки → результат по столбцам: для каждого столбца
одна величина. axis=1 сворачивает столбцы → результат по строкам.
Проверка: sum(axis=0) = [12,15,18,21] — суммы столбцов, не строк.
""")

# Задача 11

sep("Задача 11. keepdims и broadcasting")
rng = np.random.default_rng(42)
X = rng.normal(size=(5, 3))
m1 = X.mean(axis=0)
m2 = X.mean(axis=0, keepdims=True)
print("X.shape =", X.shape)
print("mean(axis=0)               shape:", m1.shape)
print("mean(axis=0, keepdims=True) shape:", m2.shape)
print("(X - m1).shape =", (X - m1).shape)
print("(X - m2).shape =", (X - m2).shape)
s1 = X.std(axis=1)
s2 = X.std(axis=1, keepdims=True)
print("std(axis=1)               shape:", s1.shape)
print("std(axis=1, keepdims=True) shape:", s2.shape)
Xn = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)
print("mean по строкам после нормировки:", Xn.mean(axis=1))
print("std  по строкам после нормировки:", Xn.std(axis=1))
print("""
keepdims=True сохраняет «свёрнутую» ось длины 1 → (1,3) или (5,1).
Это позволяет broadcasting'у автоматически выровнять формы: X - m2
работает без reshape. Без keepdims (3,) тоже broadcast'ится с (5,3), но
в сложных выражениях keepdims делает намерение явным и защищает от
случайной ошибки формы.
""")

# Задача 12

sep("Задача 12. Срез — view, не копия")
a = np.arange(10)
b = a[2:5]
b[0] = 999
print("a после b[0]=999 (b=a[2:5]):", a)
c = a[2:5].copy()
c[0] = -1
print("a после c[0]=-1 (c=copy) :", a)
print("""
Срез — view: изменение b меняет a. copy() создаёт независимый массив.
В численных методах это критично: «обрезав» данные для анализа и изменив
их, можно незаметно испортить оригинал и весь эксперимент. View —
преимущество при экономии памяти и осознанной работе с подмассивом;
баг — когда вы думали, что получили копию.
""")

# Задача 13

sep("Задача 13. Булева маска и fancy indexing")
a = np.random.default_rng(0).normal(size=20)
print("a =", a)
print("a[a > 0]          :", a[a > 0], " len =", len(a[a > 0]))
print("a[(a>-1)&(a<1)]   :", a[(a > -1) & (a < 1)], " len =", len(a[(a > -1) & (a < 1)]))
print("a[[0,5,10,15]]    :", a[[0, 5, 10, 15]])
print("a[|a|>2]          :", a[np.abs(a) > 2])
try:
    _ = a[a > 0] & (a < 1)
    print("a[a>0] & (a<1) ->", _)
except Exception as e:
    print("a[a>0] & (a<1) -> ошибка:", type(e).__name__, e)
b = a.copy()
b[b < 0] = 0
print("После b[b<0]=0:\n", b)
print("""
a[a>0] — уже выборка значений, а не булев массив. Поэтому
a[a>0] & (a<1) пытается сделать побитовое & между массивом значений и
булевым массивом → ошибка. Правильно: (a>0) & (a<1) — маска из булевых
массивов, затем a[маска].
""")

# Задача 14

sep("Задача 14. Broadcasting в реальной задаче")
rng = np.random.default_rng(1)
X = rng.normal(size=(100, 3))
print("X.shape =", X.shape)
X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
print("mean по столбцам после нормировки:", X_norm.mean(axis=0))
print("std  по столбцам после нормировки:", X_norm.std(axis=0))
diff = X_norm[:, None, :] - X_norm[None, :, :]
D = np.sqrt((diff ** 2).sum(axis=2))
print("D.shape =", D.shape)
print("diag ≈ 0?", np.allclose(np.diag(D), 0))
print("симметрична?", np.allclose(D, D.T))
print("D[0,:5] =", D[0, :5])
print("""
Нормировка столбцов через broadcasting: (100,3) - (3,) → (100,3).
Попарные расстояния: X_norm[:,None,:] → (100,1,3), X_norm[None,:,:] →
(1,100,3); разность → (100,100,3); сумма квадратов по axis=2 → (100,100).
Без циклов.
""")

# Задача 15

sep("Задача 15. Полный кейс")
rng = np.random.default_rng(42)
raw = rng.normal(loc=20.0, scale=2.0, size=(30, 4))
raw[7, 2] = 100.0

print("1) shape/dtype/size:", raw.shape, raw.dtype, raw.size)

mu = raw.mean(axis=0)
sd = raw.std(axis=0)
out_mask = np.abs(raw - mu) > 3 * sd
print("2) выбросов:", out_mask.sum())
print("   маска:\n", out_mask)

raw_nan = raw.copy().astype(float)
raw_nan[out_mask] = np.nan
col_means = np.nanmean(raw_nan, axis=0)
cleaned = np.where(np.isnan(raw_nan), col_means, raw_nan)
print("3) cleaned[7,2] =", cleaned[7, 2], " (было 100)")
print("   np.isnan(raw_nan).sum() =", np.isnan(raw_nan).sum())

T = cleaned.T
back = T.T
print("4) T.shape =", T.shape, " equal after T.T:", np.array_equal(cleaned, back))

flat = cleaned.ravel()
restored = flat.reshape(30, 4)
print("5) flat.shape =", flat.shape, " equal:", np.array_equal(cleaned, restored))

print("6) mean per sensor:", cleaned.mean(axis=0))
print("   std  per sensor:", cleaned.std(axis=0))

Z = (cleaned - cleaned.mean(axis=0)) / cleaned.std(axis=0)
print("7) Z.mean(axis=0) =", Z.mean(axis=0))
print("   Z.std(axis=0)  =", Z.std(axis=0))

print("""
Вывод:
- copy() понадобился в шаге 3 (raw_nan = raw.copy()), чтобы не портить
  исходный raw при замене выбросов на NaN.
- broadcasting сработал в шагах 6–7 ((30,4)-(4,)) и в out_mask ((raw-mu)>3*sd).
- Ошибка формы могла бы возникнуть при неверном axis (mean(axis=1) вместо
  axis=0) или при попытке вычесть (30,) из (30,4) без reshape/keepdims.
""")

# Бонус 16 (кратко): integer overflow в арифметике

sep("Бонус 16. Типичный баг: integer overflow (int8/int16)")
b = np.array([20000, 20000], dtype=np.int16)
print("b int16 =", b)
try:
    print("b + b   =", b + b, " dtype:", (b + b).dtype)
except Exception as e:
    print("b + b ->", type(e).__name__, e)
print("b.astype(np.int32) + b.astype(np.int32) =",
      b.astype(np.int32) + b.astype(np.int32))
print("""
Типовой баг (встречается на StackOverflow): арифметика int16/int8
переполняется молча (40000 > 32767 → отрицательное). Исправление:
явный .astype(np.int32/int64) или dtype=np.int64 в агрегациях.
""")