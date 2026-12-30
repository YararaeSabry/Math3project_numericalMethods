import tkinter as tk
from tkinter import ttk

from bisection import bisection
from jacobi_seidel import gauss_seidel, jacobi
from main import format_table, make_function, parse_matrix, parse_numbers
from newton_raphson import newton_raphson
from regression import (exponential_regression, linear_regression,
                        quadratic_regression)
from secant import modified_secant, secant

METHODS = ["Bisection", "Secant", "Modified Secant", "Newton-Raphson",
           "Jacobi", "Gauss-Seidel", "Linear Regression",
           "Exponential Regression", "Quadratic Regression"]
HINTS = {"Bisection": "Values: a  b", "Secant": "Values: x0  x1",
         "Modified Secant": "Values: x0  delta", "Newton-Raphson": "Values: x0",
         "Jacobi": "Data: A rows, then b, then x0",
         "Gauss-Seidel": "Data: A rows, then b, then x0",
         "Linear Regression": "Data: x row, then y row",
         "Exponential Regression": "Data: x row, then y row",
         "Quadratic Regression": "Data: x row, then y row"}


def run_ui():
    window = tk.Tk()
    window.title("Numerical Methods")
    tk.Label(window, text="Numerical Methods", font=("Arial", 16, "bold")).pack(pady=8)

    method = tk.StringVar(value="Bisection")
    box = ttk.Combobox(window, textvariable=method, values=METHODS,
                       state="readonly", width=28)
    box.pack()
    hint = tk.Label(window, text=HINTS["Bisection"], fg="gray")
    hint.pack(pady=4)

    fields = {}
    for label, default in [("f(x)", "x^3 - x - 2"), ("f'(x) optional", ""),
                           ("Values", "1 2"), ("Iterations", "20"),
                           ("Tolerance", "0.0001")]:
        row = tk.Frame(window)
        row.pack(pady=2)
        tk.Label(row, text=label, width=14, anchor="w").pack(side="left")
        entry = tk.Entry(row, width=32)
        entry.insert(0, default)
        entry.pack(side="left")
        fields[label] = entry

    basis = tk.StringVar(value="error")
    row = tk.Frame(window)
    row.pack(pady=4)
    tk.Label(row, text="Stop by:").pack(side="left")
    for text, value in [("Iterations", "iterations"), ("Error", "error"),
                        ("f(x) ~ 0", "fx")]:
        tk.Radiobutton(row, text=text, variable=basis, value=value).pack(side="left")

    data = tk.Text(window, width=56, height=5, font=("Consolas", 10))
    data.pack()
    # Ready-made example data for each method, so Solve works at once.
    EXAMPLES = {"Bisection": ("1 2", ""), "Secant": ("1 2", ""),
                "Modified Secant": ("1 0.01", ""), "Newton-Raphson": ("1", ""),
                "Jacobi": ("", "10 -1 2\n-1 11 -1\n2 -1 10\n6 25 -11\n0 0 0"),
                "Gauss-Seidel": ("", "10 -1 2\n-1 11 -1\n2 -1 10\n6 25 -11\n0 0 0"),
                "Linear Regression": ("", "1 2 3 4 5\n2 4 5 4 5"),
                "Exponential Regression": ("", "0 1 2 3\n1 2.7 7.4 20.1"),
                "Quadratic Regression": ("", "0 1 2 3 4\n1 2 5 10 17")}

    def load_example(event=None):
        values, rows = EXAMPLES[method.get()]
        hint.config(text=HINTS[method.get()])
        fields["Values"].delete(0, tk.END); fields["Values"].insert(0, values)
        data.delete("1.0", tk.END); data.insert("1.0", rows)

    box.bind("<<ComboboxSelected>>", load_example)
    load_example()
    output = tk.Text(window, width=74, height=15, font=("Consolas", 10))
    output.pack(pady=6)

    def solve():
        name = method.get()
        try:
            max_iterations = int(fields["Iterations"].get())
            tol = float(fields["Tolerance"].get())
            values = parse_numbers(fields["Values"].get())
            data_rows = parse_matrix(data.get("1.0", tk.END))
            if name in ("Jacobi", "Gauss-Seidel"):
                func = jacobi if name == "Jacobi" else gauss_seidel
                x, rows = func(data_rows[:-2], data_rows[-2], data_rows[-1],
                               max_iterations, tol, basis.get())
                headers = ["i"] + [f"x{k + 1}" for k in range(len(x))] + ["error"]
                answer = "  ".join(f"x{k + 1} = {x[k]:.8g}" for k in range(len(x)))
                text = f"{name}\n{answer}\n\n" + format_table(headers, rows)
            elif "Regression" in name:
                xs, ys = data_rows[0], data_rows[1]
                if name == "Linear Regression":
                    a0, a1, r2 = linear_regression(xs, ys)
                    equation = f"y = {a0:.8g} + {a1:.8g} x"
                elif name == "Exponential Regression":
                    A, b, r2 = exponential_regression(xs, ys)
                    equation = f"y = {A:.8g} e^({b:.8g} x)"
                else:
                    a0, a1, a2, r2 = quadratic_regression(xs, ys)
                    equation = f"y = {a0:.8g} + {a1:.8g} x + {a2:.8g} x^2"
                text = f"{name}\n{equation}\nR^2 = {r2:.8g}"
            else:
                f = make_function(fields["f(x)"].get())
                if name == "Bisection":
                    root, rows = bisection(f, values[0], values[1],
                                           max_iterations, tol, basis.get())
                    headers = ["i", "a", "b", "xr", "f(xr)", "error"]
                elif name == "Secant":
                    root, rows = secant(f, values[0], values[1],
                                        max_iterations, tol, basis.get())
                    headers = ["i", "x0", "x1", "x", "f(x)", "error"]
                elif name == "Modified Secant":
                    root, rows = modified_secant(f, values[0], values[1],
                                                 max_iterations, tol, basis.get())
                    headers = ["i", "x", "x_new", "f(x_new)", "error"]
                else:
                    df_text = fields["f'(x) optional"].get().strip()
                    df = make_function(df_text) if df_text else None
                    root, rows = newton_raphson(f, df, values[0],
                                                max_iterations, tol, basis.get())
                    headers = ["i", "x", "x_new", "f(x_new)", "error"]
                text = f"{name}\nRoot = {root:.10g}\n\n" + format_table(headers, rows)
        except Exception as error:
            text = f"Error: {error}"
        output.delete("1.0", tk.END)
        output.insert(tk.END, text)

    tk.Button(window, text="Solve", width=18, command=solve).pack(pady=4)
    window.mainloop()
