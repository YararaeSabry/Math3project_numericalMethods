from helpers import numeric_derivative, should_stop


def newton_raphson(f, df, x, max_iterations, tol, mode):
    # Newton بيستخدم المماس: x_new = x - f(x) / f'(x).
    rows = []
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        fx = f(x)
        # لو المستخدم كتب المشتقة بنستخدمها، لو لا بنحسب مشتقة عددية تقريبية.
        dfx = df(x) if df is not None else numeric_derivative(f, x)

        if dfx == 0:
            raise ValueError("Newton-Raphson stopped because f'(x) = 0.")

        x_new = x - fx / dfx
        f_new = f(x_new)
        error = abs(x_new - x)
        rows.append([i, x, x_new, f_new, error])

        x = x_new
        if f_new == 0 or should_stop(mode, i, max_iterations, error, f_new, tol):
            break

    return x, used, rows
