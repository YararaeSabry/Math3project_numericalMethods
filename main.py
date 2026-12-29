import math


def make_function(text):
    text = text.strip().replace("^", "**")
    if not text:
        raise ValueError("Enter f(x) first.")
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
    text = text.replace(",", " ").replace(";", " ")
    return [float(part) for part in text.split()]


def parse_matrix(text):
    rows = []
    for line in text.splitlines():
        if line.strip():
            rows.append(parse_numbers(line))
    return rows


def format_table(headers, rows):
    text_rows = [[f"{value:.8g}" for value in row] for row in rows]
    widths = [len(header) for header in headers]
    for row in text_rows:
        for i in range(len(headers)):
            widths[i] = max(widths[i], len(row[i]))
    lines = ["  ".join(headers[i].rjust(widths[i]) for i in range(len(headers)))]
    lines.append("  ".join("-" * widths[i] for i in range(len(headers))))
    for row in text_rows:
        lines.append("  ".join(row[i].rjust(widths[i]) for i in range(len(headers))))
    return "\n".join(lines)


if __name__ == "__main__":
    from gui import run_ui
    run_ui()
