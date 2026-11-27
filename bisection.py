from helpers import should_stop


def bisection(f, a, b, max_iterations, tol, mode):
    # Bisection بتبدأ بـ interval [a,b]، ولازم f(a) و f(b) يكونوا عكس بعض في الإشارة.
    fa = f(a)
    fb = f(b)

    if fa == 0:
        return a, 0, [[0, a, b, a, fa, 0]]
    if fb == 0:
        return b, 0, [[0, a, b, b, fb, 0]]
    if fa * fb > 0:
        raise ValueError("Bisection needs f(a) and f(b) with opposite signs.")

    rows = []
    x = a
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        # كل مرة ناخد نقطة النص، والـ error هو نص طول الـ interval الحالي.
        x = (a + b) / 2
        fx = f(x)
        error = (b - a) / 2
        rows.append([i, a, b, x, fx, error])

        if fx == 0 or should_stop(mode, i, max_iterations, error, fx, tol):
            break

        # بنشوف الجذر في النص الشمال ولا اليمين، ونصغّر الـ interval على أساسه.
        if fa * fx < 0:
            b = x
            fb = fx
        else:
            a = x
            fa = fx

    return x, used, rows
