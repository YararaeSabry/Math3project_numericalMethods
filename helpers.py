# math هنا عشان دوال زي sin و cos و exp و log.
# المشتقة مش بنجيبها من مكتبة خارجية.
import math


def make_function(text):
    # المستخدم بيكتب الدالة كنص، فبنحوّلها لدالة Python نقدر نعوض فيها بـ x.
    # كمان بنحوّل ^ إلى ** لأن دي علامة الأس في Python.
    text = text.strip().replace("^", "**")
    if not text:
        raise ValueError("Enter f(x) first.")

    allowed = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp,
        "log": math.log,
        "sqrt": math.sqrt,
        "abs": abs,
        "pi": math.pi,
        "e": math.e,
    }

    def f(x):
        values = dict(allowed)
        values["x"] = x
        return eval(text, {"__builtins__": {}}, values)

    return f


def numeric_derivative(f, x):
    # دي مشتقة عددية تقريبية، بنستخدمها بس لو المستخدم مدخلش f'(x) بنفسه.
    # الفكرة: ناخد نقطة قبل x ونقطة بعد x ونحسب الميل بينهم.
    h = 1e-6
    return (f(x + h) - f(x - h)) / (2 * h)


def should_stop(mode, iteration, max_iterations, error, fx, tol):
    # هنا شروط التوقف:
    # 1) لو وصلنا لعدد iterations المحدد نوقف.
    # 2) لو المستخدم اختار error، نوقف لما error <= tolerance.
    # 3) لو اختار f(x) قريبة من الصفر، نوقف لما |f(x)| <= tolerance.
    if iteration >= max_iterations:
        return True
    if mode == "error":
        return error <= tol
    if mode == "fx":
        return abs(fx) <= tol
    return False


def parse_numbers(text):
    # بنحوّل النص اللي المستخدم كتبه لأرقام، سواء فاصلها بمسافة أو فاصلة.
    text = text.replace(",", " ").replace(";", " ").replace("\n", " ")
    return [float(part) for part in text.split() if part.strip()]


def parse_matrix(text):
    # كل سطر في المصفوفة يعتبر صف لوحده.
    rows = []
    for line in text.replace(";", "\n").splitlines():
        if line.strip():
            rows.append(parse_numbers(line))
    return rows


def format_value(value):
    if isinstance(value, int):
        return str(value)
    return f"{value:.10g}"


def format_table(headers, rows):
    # بنرتب النتائج في جدول بسيط عشان تظهر بشكل واضح في الـ GUI.
    text_rows = [[format_value(value) for value in row] for row in rows]
    widths = []
    for col, header in enumerate(headers):
        width = len(header)
        for row in text_rows:
            width = max(width, len(row[col]))
        widths.append(width)

    lines = []
    lines.append("  ".join(headers[i].rjust(widths[i]) for i in range(len(headers))))
    lines.append("  ".join("-" * widths[i] for i in range(len(headers))))
    for row in text_rows:
        lines.append("  ".join(row[i].rjust(widths[i]) for i in range(len(row))))
    return "\n".join(lines)
