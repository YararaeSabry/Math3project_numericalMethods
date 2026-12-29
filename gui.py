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

HINTS = {
    "Bisection": "Values: a  b        Example: 1  2",
    "Secant": "Values: x0  x1        Example: 1  2",
    "Modified Secant": "Values: x0  delta        Example: 1.5  0.01",
    "Newton-Raphson": "Values: x0        Example: 1.5",
    "Jacobi": "Data box: matrix A rows, then b, then x0 (one row each)",
    "Gauss-Seidel": "Data box: matrix A rows, then b, then x0 (one row each)",
    "Linear Regression": "Data box: x values in row 1, y values in row 2",
    "Exponential Regression": "Data box: x values in row 1, y values in row 2",
    "Quadratic Regression": "Data box: x values in row 1, y values in row 2",
}


def run_ui():
    window = tk.Tk()
    window.title("Numerical Methods")
    window.geometry("640x620")

    tk.Label(window, text="Numerical Methods", font=("Arial", 16, "bold")).pack(pady=8)

    method = tk.StringVar(value="Bisection")
    box = ttk.Combobox(window, textvariable=method, values=METHODS,
                       state="readonly", width=28)
    box.pack()

    hint = tk.Label(window, text=HINTS["Bisection"], fg="gray")
    hint.pack(pady=4)
    box.bind("<<ComboboxSelected>>",
             lambda event: hint.config(text=HINTS[method.get()]))

    fields = {}
    for label, default in [("f(x)", "x^3 - x - 2"), ("f'(x) (optional)", ""),
                           ("Values", "1 2"), ("Iterations", "20"),
                           ("Tolerance", "0.0001")]:
        row = tk.Frame(window)
        row.pack(pady=2)
        tk.Label(row, text=label, width=16, anchor="w").pack(side="left")
        entry = tk.Entry(row, width=34)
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

    tk.Label(window, text="Data (for Jacobi / Seidel / Regression)").pack()
    data = tk.Text(window, width=58, height=5, font=("Consolas", 10))
    data.insert("1.0", "10 -1 2\n-1 11 -1\n2 -1 10\n6 25 -11\n0 0 0")
    data.pack()

    output = tk.Text(window, width=76, height=16, font=("Consolas", 10))
    output.pack(pady=6)

    def show(text):
        output.delete("1.0", tk.END)
        output.insert(tk.END, text)

    def solve():
        name = method.get()
        try:
            max_iterations = int(fields["Iterations"].get())
            tol = float(fields["Tolerance"].get())
            values = parse_numbers(fields["Values"].get())
            rows_data = parse_matrix(data.get("1.0", tk.END))

            if name in ("Jacobi", "Gauss-Seidel"):
                A, b, x0 = rows_data[:-2], rows_data[-2], rows_data[-1]
                func = jacobi if name == "Jacobi" else gauss_seidel
                x, rows = func(A, b, x0, max_iterations, tol, basis.get())
                headers = ["i"] + [f"x{k + 1}" for k in range(len(x))] + ["error"]
                answer = "  ".join(f"x{k + 1} = {x[k]:.8g}" for k in range(len(x)))
                show(f"{name}\n{answer}\n\n" + format_table(headers, rows))
                return

            if "Regression" in name:
                xs, ys = rows_data[0], rows_data[1]
                if name == "Linear Regression":
                    a0, a1, r2 = linear_regression(xs, ys)
                    equation = f"y = {a0:.8g} + {a1:.8g} x"
                elif name == "Exponential Regression":
                    A, b, r2 = exponential_regression(xs, ys)
                    equation = f"y = {A:.8g} e^({b:.8g} x)"
                else:
                    a0, a1, a2, r2 = quadratic_regression(xs, ys)
                    equation = f"y = {a0:.8g} + {a1:.8g} x + {a2:.8g} x^2"
                show(f"{name}\n{equation}\nR^2 = {r2:.8g}")
                return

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
                df_text = fields["f'(x) (optional)"].get().strip()
                df = make_function(df_text) if df_text else None
                root, rows = newton_raphson(f, df, values[0],
                                            max_iterations, tol, basis.get())
                headers = ["i", "x", "x_new", "f(x_new)", "error"]
            show(f"{name}\nRoot = {root:.10g}\n\n" + format_table(headers, rows))
        except Exception as error:
            show(f"Error: {error}")

    tk.Button(window, text="Solve", width=18, command=solve).pack(pady=4)
    window.mainloop()


if __name__ == "__main__":
    run_ui()
