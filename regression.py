import math


def r_squared(ys, predictions):
    # R^2 = 1 - SS_res / SS_tot, closer to 1 means a better fit
    y_mean = sum(ys) / len(ys)
    ss_tot = sum((y - y_mean) ** 2 for y in ys)
    ss_res = sum((ys[i] - predictions[i]) ** 2 for i in range(len(ys)))
    return 1 - ss_res / ss_tot if ss_tot else 0


def linear_regression(xs, ys):
    # y = a0 + a1*x, a1 = (n*Sxy - Sx*Sy) / (n*Sx2 - Sx^2)
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("x and y must have the same size, at least 2 points.")
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(xs[i] * ys[i] for i in range(n))
    if n * sxx - sx * sx == 0:
        raise ValueError("All x values are the same, cannot fit a line.")
    a1 = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    a0 = (sy - a1 * sx) / n
    return a0, a1, r_squared(ys, [a0 + a1 * x for x in xs])


def exponential_regression(xs, ys):
    # y = A*e^(b*x): take ln(y) to make it a straight line
    if any(y <= 0 for y in ys):
        raise ValueError("Exponential regression needs all y values > 0.")
    a0, b, _ = linear_regression(xs, [math.log(y) for y in ys])
    A = math.exp(a0)
    return A, b, r_squared(ys, [A * math.exp(b * x) for x in xs])


def quadratic_regression(xs, ys):
    # y = a0 + a1*x + a2*x^2 from the normal equations
    if len(xs) != len(ys) or len(xs) < 3:
        raise ValueError("Quadratic regression needs at least 3 points.")
    sums = [sum(x ** p for x in xs) for p in range(5)]
    A = [[len(xs), sums[1], sums[2]],
         [sums[1], sums[2], sums[3]],
         [sums[2], sums[3], sums[4]]]
    b = [sum(ys), sum(xs[i] * ys[i] for i in range(len(xs))),
         sum(xs[i] ** 2 * ys[i] for i in range(len(xs)))]
    a0, a1, a2 = solve_3x3(A, b)
    return a0, a1, a2, r_squared(ys, [a0 + a1 * x + a2 * x * x for x in xs])


def solve_3x3(A, b):
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(3):
        pivot = max(range(col, 3), key=lambda r: abs(M[r][col]))
        M[col], M[pivot] = M[pivot], M[col]
        pivot_value = M[col][col]
        for j in range(col, 4):
            M[col][j] /= pivot_value
        for r in range(3):
            if r != col:
                factor = M[r][col]
                for j in range(col, 4):
                    M[r][j] -= factor * M[col][j]
    return [M[i][3] for i in range(3)]
