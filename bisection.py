from main import should_stop


def bisection(f, a, b, max_iterations, tol, basis):
    # xr = (a + b) / 2, keep the half where f changes sign
    fa = f(a)
    fb = f(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")
    rows = []
    x = a
    for i in range(1, max_iterations + 1):
        x = (a + b) / 2
        fx = f(x)
        error = (b - a) / 2
        rows.append([i, a, b, x, fx, error])
        if fx == 0 or should_stop(basis, i, max_iterations, error, fx, tol):
            break
        if fa * fx < 0:
            b = x
            fb = fx
        else:
            a = x
            fa = fx
    return x, rows
