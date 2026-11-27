from helpers import should_stop


def secant(f, x0, x1, max_iterations, tol, mode):
    # Secant بتبدأ بتخمينين، وبتقرّب المشتقة بميل الخط بين آخر نقطتين.
    rows = []
    x = x1
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        f0 = f(x0)
        f1 = f(x1)

        if f1 - f0 == 0:
            raise ValueError("Secant stopped because f(x1) - f(x0) = 0.")

        # دي معادلة Secant نفسها، والـ error هو الفرق بين x الجديدة وآخر x.
        x = x1 - f1 * (x1 - x0) / (f1 - f0)
        fx = f(x)
        error = abs(x - x1)
        rows.append([i, x0, x1, x, fx, error])

        if fx == 0 or should_stop(mode, i, max_iterations, error, fx, tol):
            break

        x0 = x1
        x1 = x

    return x, used, rows


def modified_secant(f, x, delta, max_iterations, tol, mode):
    # Modified Secant بتبدأ بتخمين واحد، ونعمل نقطة قريبة منه باستخدام delta.
    if delta == 0:
        raise ValueError("Delta must not be zero.")

    rows = []
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        fx = f(x)
        # step هي المسافة الصغيرة اللي بنبعد بيها عن x عشان نقدّر الميل.
        step = delta * x if x != 0 else delta
        denominator = f(x + step) - fx

        if denominator == 0:
            raise ValueError("Modified Secant stopped because the denominator is zero.")

        x_new = x - step * fx / denominator
        f_new = f(x_new)
        error = abs(x_new - x)
        rows.append([i, x, x_new, f_new, error])

        x = x_new
        if f_new == 0 or should_stop(mode, i, max_iterations, error, f_new, tol):
            break

    return x, used, rows
