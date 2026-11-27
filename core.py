# core.py هو الجزء المشترك بين نسخة Tkinter ونسخة Streamlit.
# هنا بنربط اختيار المستخدم بالطريقة المناسبة، والحسابات نفسها في ملفات الطرق.
import math

from bisection import bisection
from helpers import format_table, make_function, parse_matrix, parse_numbers
from jacobi_seidel import gauss_seidel, jacobi
from newton_raphson import newton_raphson
from regression import exponential_regression, linear_regression, quadratic_regression
from secant import modified_secant, secant


GROUPS = [
    "Bisection",
    "Secant & Modified Secant",
    "Jacobi & Seidel",
    "Newton-Raphson",
    "Regression & Non-Regression",
]

SUBMETHODS = {
    "Secant & Modified Secant": ["Secant", "Modified Secant"],
    "Jacobi & Seidel": ["Jacobi", "Gauss-Seidel"],
    "Regression & Non-Regression": ["Linear Regression", "Nonlinear Regression"],
}

NONLINEAR_MODELS = ["Exponential Regression", "Quadratic Regression"]
REGRESSION_METHODS = ["Linear Regression", "Exponential Regression", "Quadratic Regression"]


def final_method(data):
    # بنحوّل اختيار المجموعة والاختيار الفرعي لاسم الطريقة النهائية.
    group = data.get("group", "")
    if group == "Bisection":
        return "Bisection"
    if group == "Newton-Raphson":
        return "Newton-Raphson"
    if group in ("Secant & Modified Secant", "Jacobi & Seidel"):
        return data.get("method", "")
    if group == "Regression & Non-Regression":
        if data.get("method") == "Linear Regression":
            return "Linear Regression"
        if data.get("method") == "Nonlinear Regression":
            return data.get("model", "")
    return ""


def get_steps(data):
    # الخطوات بتتغير حسب الطريقة: بعض الطرق محتاجة اختيار فرعي أو موديل.
    steps = ["group"]
    if data.get("group") in SUBMETHODS:
        steps.append("submethod")
    if data.get("group") == "Regression & Non-Regression" and data.get("method") == "Nonlinear Regression":
        steps.append("model")
    steps.append("inputs")
    if data.get("group") != "Regression & Non-Regression":
        steps.append("stopping")
    steps.append("result")
    return steps


def input_fields(method):
    # كل طريقة بتطلب البيانات اللي محتاجاها بس.
    if method == "Bisection":
        return [("f", "f(x)"), ("a", "a"), ("b", "b")]
    if method == "Secant":
        return [("f", "f(x)"), ("x0", "x0"), ("x1", "x1")]
    if method == "Modified Secant":
        return [("f", "f(x)"), ("x0", "x0"), ("delta", "delta")]
    if method == "Newton-Raphson":
        return [("f", "f(x)"), ("df", "f'(x) (optional)"), ("x0", "x0")]
    if method in ("Jacobi", "Gauss-Seidel"):
        return [("A", "Matrix A (one row per line)"), ("b", "Vector b"), ("x0", "Initial guess x0")]
    return [("x", "x values"), ("y", "y values"), ("predict", "Predict at x (optional)")]


def required_text(inputs, key, label):
    text = inputs.get(key, "").strip()
    if not text:
        raise ValueError(f"Enter {label}.")
    return text


def required_float(inputs, key, label):
    return float(required_text(inputs, key, label))


def required_int(inputs, key, label):
    value = int(required_float(inputs, key, label))
    if value <= 0:
        raise ValueError(f"{label} must be positive.")
    return value


def get_stop_values(data):
    # هنا بنحوّل اختيار التوقف لقيم تقدر الطرق تستخدمها.
    choice = data.get("stop_choice", "")
    values = data.get("stop_values", {})
    if choice == "iterations":
        return "iterations", required_int(values, "iterations", "number of iterations"), 0
    if choice == "tolerance":
        tol = required_float(values, "tolerance", "tolerance")
        if tol <= 0:
            raise ValueError("Tolerance must be positive.")
        return "error", required_int(values, "max_iterations", "max iterations"), tol
    if choice == "default":
        # الاختيار ده معناه نمشي لحد ما f(x) تقرب من الصفر، بحد أقصى 100 iteration للأمان.
        return "fx", 100, 1e-6
    raise ValueError("Choose how the method should stop.")


def calculate_result(data):
    # الدالة دي بتاخد اختيارات المستخدم وتنده الطريقة المناسبة من ملفها.
    method = final_method(data)
    inputs = data.get("inputs", {})

    if method in ("Bisection", "Secant", "Modified Secant", "Newton-Raphson"):
        f = make_function(required_text(inputs, "f", "f(x)"))
        mode, max_iterations, tol = get_stop_values(data)
        if method == "Bisection":
            a = required_float(inputs, "a", "a")
            b = required_float(inputs, "b", "b")
            root_value, used, rows = bisection(f, a, b, max_iterations, tol, mode)
            headers = ["iter", "a", "b", "x", "f(x)", "error"]
        elif method == "Secant":
            x0 = required_float(inputs, "x0", "x0")
            x1 = required_float(inputs, "x1", "x1")
            root_value, used, rows = secant(f, x0, x1, max_iterations, tol, mode)
            headers = ["iter", "x0", "x1", "x_new", "f(x_new)", "error"]
        elif method == "Modified Secant":
            x0 = required_float(inputs, "x0", "x0")
            delta = required_float(inputs, "delta", "delta")
            root_value, used, rows = modified_secant(f, x0, delta, max_iterations, tol, mode)
            headers = ["iter", "x_old", "x_new", "f(x_new)", "error"]
        else:
            x0 = required_float(inputs, "x0", "x0")
            # لو f'(x) فاضية، newton_raphson بيحسب مشتقة عددية تقريبية بدلها.
            df_text = inputs.get("df", "").strip()
            df = make_function(df_text) if df_text else None
            root_value, used, rows = newton_raphson(f, df, x0, max_iterations, tol, mode)
            headers = ["iter", "x_old", "x_new", "f(x_new)", "error"]

        text = f"Method: {method}\nRoot = {root_value:.12g}\nIterations used = {used}\n\n"
        return text + format_table(headers, rows)

    if method in ("Jacobi", "Gauss-Seidel"):
        A = parse_matrix(required_text(inputs, "A", "matrix A"))
        b = parse_numbers(required_text(inputs, "b", "vector b"))
        x0 = parse_numbers(required_text(inputs, "x0", "initial guess x0"))
        mode, max_iterations, tol = get_stop_values(data)
        if method == "Jacobi":
            solution, used, rows = jacobi(A, b, x0, max_iterations, tol, mode)
        else:
            solution, used, rows = gauss_seidel(A, b, x0, max_iterations, tol, mode)
        headers = ["iter"] + [f"x{i + 1}" for i in range(len(solution))] + ["error"]
        text = f"Method: {method}\nSolution = {solution}\nIterations used = {used}\n\n"
        return text + format_table(headers, rows)

    if method in REGRESSION_METHODS:
        xs = parse_numbers(required_text(inputs, "x", "x values"))
        ys = parse_numbers(required_text(inputs, "y", "y values"))
        predict_text = inputs.get("predict", "").strip()
        predict_x = float(predict_text) if predict_text else None

        if method == "Linear Regression":
            a0, a1, r2 = linear_regression(xs, ys)
            text = f"Model: y = a0 + a1*x\na0 = {a0:.12g}\na1 = {a1:.12g}\nR^2 = {r2:.12g}\n"
            if predict_x is not None:
                text += f"Prediction at x = {predict_x:g}: {a0 + a1 * predict_x:.12g}\n"
            return text
        if method == "Exponential Regression":
            A, b, r2 = exponential_regression(xs, ys)
            text = f"Model: y = A*exp(b*x)\nA = {A:.12g}\nb = {b:.12g}\nR^2 = {r2:.12g}\n"
            if predict_x is not None:
                text += f"Prediction at x = {predict_x:g}: {A * math.exp(b * predict_x):.12g}\n"
            return text
        a0, a1, a2, r2 = quadratic_regression(xs, ys)
        text = f"Model: y = a0 + a1*x + a2*x^2\na0 = {a0:.12g}\na1 = {a1:.12g}\na2 = {a2:.12g}\nR^2 = {r2:.12g}\n"
        if predict_x is not None:
            text += f"Prediction at x = {predict_x:g}: {a0 + a1 * predict_x + a2 * predict_x * predict_x:.12g}\n"
        return text

    raise ValueError("Choose a method first.")
