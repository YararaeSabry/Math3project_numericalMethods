from main import derivative, should_stop


def newton_raphson(f, df, x, max_iterations, tol, basis):
    # x_new = x - f(x) / f'(x)
    rows = []
    for i in range(1, max_iterations + 1):
        fx = f(x)
        dfx = df(x) if df is not None else derivative(f, x)
        if dfx == 0:
            raise ValueError("f'(x) = 0, cannot continue.")
        x_new = x - fx / dfx
        f_new = f(x_new)
        error = abs(x_new - x)
        rows.append([i, x, x_new, f_new, error])
        x = x_new
        if f_new == 0 or should_stop(basis, i, max_iterations, error, f_new, tol):
            break
    return x, rows
