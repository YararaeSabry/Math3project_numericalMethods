from helpers import should_stop


def check_system(A, b, x):
    # بنتأكد إن أبعاد المصفوفة والمتجهات مظبوطة قبل ما نبدأ الحل.
    n = len(b)
    if n == 0:
        raise ValueError("Enter b first.")
    if len(A) != n:
        raise ValueError("Matrix A must have the same number of rows as b.")
    for row in A:
        if len(row) != n:
            raise ValueError("Matrix A must be square.")
    if len(x) != n:
        raise ValueError("Initial guess x0 must have the same size as b.")
    for i in range(n):
        if A[i][i] == 0:
            raise ValueError("Diagonal elements must not be zero.")
    return n


def system_residual(A, b, x):
    # الـ residual بيقيس الحل الحالي بعيد قد إيه عن تحقيق Ax=b.
    worst = 0
    for i in range(len(b)):
        total = 0
        for j in range(len(b)):
            total += A[i][j] * x[j]
        worst = max(worst, abs(total - b[i]))
    return worst


def jacobi(A, b, x, max_iterations, tol, mode):
    # Jacobi بيحل Ax=b بالتكرار، وكل القيم الجديدة بتتحسب من القيم القديمة بس.
    n = check_system(A, b, x)
    rows = []
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        new_x = x[:]

        for r in range(n):
            total = b[r]
            for c in range(n):
                if c != r:
                    total -= A[r][c] * x[c]
            new_x[r] = total / A[r][r]

        # الـ error هنا أكبر فرق بين الحل الجديد والحل القديم.
        error = max(abs(new_x[k] - x[k]) for k in range(n))
        residual = system_residual(A, b, new_x)
        rows.append([i] + new_x[:] + [error])

        x = new_x
        if should_stop(mode, i, max_iterations, error, residual, tol):
            break

    return x, used, rows


def gauss_seidel(A, b, x, max_iterations, tol, mode):
    # Seidel شبه Jacobi، بس أول ما نحسب قيمة جديدة بنستخدمها فورًا.
    n = check_system(A, b, x)
    rows = []
    used = 0

    for i in range(1, max_iterations + 1):
        used = i
        new_x = x[:]

        for r in range(n):
            total = b[r]
            for c in range(n):
                # اللي اتحسب خلاص في نفس الـ iteration بنستخدم قيمته الجديدة.
                if c < r:
                    total -= A[r][c] * new_x[c]
                elif c > r:
                    total -= A[r][c] * x[c]
            new_x[r] = total / A[r][r]

        error = max(abs(new_x[k] - x[k]) for k in range(n))
        residual = system_residual(A, b, new_x)
        rows.append([i] + new_x[:] + [error])

        x = new_x
        if should_stop(mode, i, max_iterations, error, residual, tol):
            break

    return x, used, rows
