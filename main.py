import math


def make_function(text):
    text = text.strip().replace("^", "**")
    names = {"sin": math.sin, "cos": math.cos, "tan": math.tan,
             "exp": math.exp, "log": math.log, "sqrt": math.sqrt,
             "abs": abs, "pi": math.pi, "e": math.e}

    def f(x):
        values = dict(names)
        values["x"] = x
        return eval(text, {"__builtins__": {}}, values)

    return f


def derivative(f, x):
    # f'(x) ~ (f(x+h) - f(x-h)) / (2h), h = 1e-6
    h = 1e-6
    return (f(x + h) - f(x - h)) / (2 * h)


def should_stop(basis, iteration, max_iterations, error, fx, tol):
    if iteration >= max_iterations:
        return True
    if basis == "error":
        return error <= tol
    if basis == "fx":
        return abs(fx) <= tol
    return False


def parse_numbers(text):
    return [float(part) for part in text.replace(",", " ").split()]


def parse_matrix(text):
    return [parse_numbers(line) for line in text.splitlines() if line.strip()]


def format_table(headers, rows):
    lines = ["  ".join(header.rjust(12) for header in headers)]
    for row in rows:
        lines.append("  ".join(f"{value:.8g}".rjust(12) for value in row))
    return "\n".join(lines)


if __name__ == "__main__":
    from gui import run_ui
    run_ui()
