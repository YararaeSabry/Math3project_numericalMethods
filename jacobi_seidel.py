from main import should_stop


def solve_system(A, b, x, max_iterations, tol, basis, seidel):
    # x_i = (b_i - sum of A_ij * x_j) / A_ii
    # Jacobi uses old values only, Seidel uses each new value at once
    n = len(b)
    if len(A) != n or len(x) != n:
        raise ValueError("A, b and x0 must have matching sizes.")
    rows = []
    for i in range(1, max_iterations + 1):
        new_x = x[:]
        for r in range(n):
            if A[r][r] == 0:
                raise ValueError("Diagonal elements must not be zero.")
            total = b[r]
            for c in range(n):
                if c != r:
                    total -= A[r][c] * (new_x[c] if seidel and c < r else x[c])
            new_x[r] = total / A[r][r]
        error = max(abs(new_x[k] - x[k]) for k in range(n))
        rows.append([i] + new_x[:] + [error])
        x = new_x
        if should_stop(basis, i, max_iterations, error, error, tol):
            break
    return x, rows


def jacobi(A, b, x, max_iterations, tol, basis):
    return solve_system(A, b, x, max_iterations, tol, basis, False)


def gauss_seidel(A, b, x, max_iterations, tol, basis):
    return solve_system(A, b, x, max_iterations, tol, basis, True)
