import math


def r_squared(ys, predictions):
    # R^2 بيقولنا الـ model مناسب للبيانات قد إيه، وكل ما يقرب من 1 يبقى أحسن.
    y_mean = sum(ys) / len(ys)
    ss_tot = sum((y - y_mean) ** 2 for y in ys)
    ss_res = sum((ys[i] - predictions[i]) ** 2 for i in range(len(ys)))
    if ss_tot == 0:
        return 0
    return 1 - ss_res / ss_tot


def linear_regression(xs, ys):
    # Linear Regression بيجيب أحسن خط مستقيم y = a0 + a1*x للبيانات.
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("x and y must have the same size, at least 2 points.")

    n = len(xs)
    sx = sum(xs)
    sy = sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(xs[i] * ys[i] for i in range(n))

    denominator = n * sxx - sx * sx
    if denominator == 0:
        raise ValueError("Cannot fit a line because all x values are the same.")

    # دي معادلات Least Squares لحساب الميل a1 والجزء الثابت a0.
    a1 = (n * sxy - sx * sy) / denominator
    a0 = (sy - a1 * sx) / n
    predictions = [a0 + a1 * x for x in xs]
    return a0, a1, r_squared(ys, predictions)


def exponential_regression(xs, ys):
    # في الـ Exponential بناخد ln(y) عشان نحوّل المنحنى لعلاقة خطية.
    if any(y <= 0 for y in ys):
        raise ValueError("Exponential regression needs all y values > 0.")

    log_ys = [math.log(y) for y in ys]
    a0, b, _ = linear_regression(xs, log_ys)
    A = math.exp(a0)
    predictions = [A * math.exp(b * x) for x in xs]
    return A, b, r_squared(ys, predictions)


def solve_linear_system(A, b):
    # دي دالة مساعدة لحل معادلات الـ Normal Equations في Quadratic Regression.
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]

    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < 1e-12:
            raise ValueError("The normal equations cannot be solved.")
        M[col], M[pivot] = M[pivot], M[col]

        pivot_value = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pivot_value

        for r in range(n):
            if r != col:
                factor = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= factor * M[col][j]

    return [M[i][n] for i in range(n)]


def quadratic_regression(xs, ys):
    # Quadratic Regression بيجيب منحنى y = a0 + a1*x + a2*x^2.
    if len(xs) != len(ys) or len(xs) < 3:
        raise ValueError("Quadratic regression needs at least 3 points.")

    n = len(xs)
    sx = sum(xs)
    sx2 = sum(x ** 2 for x in xs)
    sx3 = sum(x ** 3 for x in xs)
    sx4 = sum(x ** 4 for x in xs)
    sy = sum(ys)
    sxy = sum(xs[i] * ys[i] for i in range(n))
    sx2y = sum((xs[i] ** 2) * ys[i] for i in range(n))

    # دي الـ Normal Equations اللي بنحلها عشان نجيب a0 و a1 و a2.
    A = [
        [n, sx, sx2],
        [sx, sx2, sx3],
        [sx2, sx3, sx4],
    ]
    b = [sy, sxy, sx2y]
    a0, a1, a2 = solve_linear_system(A, b)
    predictions = [a0 + a1 * x + a2 * x * x for x in xs]
    return a0, a1, a2, r_squared(ys, predictions)
