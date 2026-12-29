from main import should_stop


def check_system(A, b, x):
    n = len(b)
    if len(A) != n or len(x) != n:
        raise ValueError("A, b and x0 must have matching sizes.")
    for i in range(n):
        if len(A[i]) != n:
            raise ValueError("Matrix A must be square.")
        if A[i][i] == 0:
            raise ValueError("Diagonal elements must not be zero.")
    return n


def residual(A, b, x):
    # max |Ax - b|: how far x is from solving the system
    worst = 0
    for i in range(len(b)):
        total = 0
        for j in range(len(b)):
            total += A[i][j] * x[j]
        worst = max(worst, abs(total - b[i]))
    return worst


def jacobi(A, b, x, max_iterations, tol, basis):
    # x_i = (b_i - sum of A_ij * old x_j) / A_ii, old values only
    n = check_system(A, b, x)
    rows = []
    for i in range(1, max_iterations + 1):
        new_x = x[:]
        for r in range(n):
            total = b[r]
            for c in range(n):
                if c != r:
                    total -= A[r][c] * x[c]
            new_x[r] = total / A[r][r]
        error = max(abs(new_x[k] - x[k]) for k in range(n))
        rows.append([i] + new_x[:] + [error])
        x = new_x
        if should_stop(basis, i, max_iterations, error, residual(A, b, x), tol):
            break
    return x, rows


def gauss_seidel(A, b, x, max_iterations, tol, basis):
    # Same formula as Jacobi, but use each new value at once
    n = check_system(A, b, x)
    rows = []
    for i in range(1, max_iterations + 1):
        new_x = x[:]
        for r in range(n):
            total = b[r]
            for c in range(n):
                if c < r:
                    total -= A[r][c] * new_x[c]
                elif c > r:
                    total -= A[r][c] * x[c]
            new_x[r] = total / A[r][r]
        error = max(abs(new_x[k] - x[k]) for k in range(n))
        rows.append([i] + new_x[:] + [error])
        x = new_x
        if should_stop(basis, i, max_iterations, error, residual(A, b, x), tol):
            break
    return x, rows
