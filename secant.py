from main import should_stop


def secant(f, x0, x1, max_iterations, tol, basis):
    # x = x1 - f(x1)(x1 - x0) / (f(x1) - f(x0))
    rows = []
    x = x1
    for i in range(1, max_iterations + 1):
        f0 = f(x0)
        f1 = f(x1)
        if f1 - f0 == 0:
            raise ValueError("f(x1) - f(x0) = 0, cannot continue.")
        x = x1 - f1 * (x1 - x0) / (f1 - f0)
        fx = f(x)
        error = abs(x - x1)
        rows.append([i, x0, x1, x, fx, error])
        if fx == 0 or should_stop(basis, i, max_iterations, error, fx, tol):
            break
        x0 = x1
        x1 = x
    return x, rows


def modified_secant(f, x, delta, max_iterations, tol, basis):
    # x_new = x - delta*x*f(x) / (f(x + delta*x) - f(x))
    rows = []
    for i in range(1, max_iterations + 1):
        fx = f(x)
        step = delta * x if x != 0 else delta
        denominator = f(x + step) - fx
        if denominator == 0:
            raise ValueError("Denominator is zero, cannot continue.")
        x_new = x - step * fx / denominator
        f_new = f(x_new)
        error = abs(x_new - x)
        rows.append([i, x, x_new, f_new, error])
        x = x_new
        if f_new == 0 or should_stop(basis, i, max_iterations, error, f_new, tol):
            break
    return x, rows
