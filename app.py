# app.py هي نسخة Streamlit من نفس المشروع.
# الواجهة هنا للويب بس، والحسابات بتتنفذ من core.py وملفات الطرق الأصلية.
import streamlit as st

from core import (
    GROUPS,
    NONLINEAR_MODELS,
    SUBMETHODS,
    calculate_result,
    final_method,
    get_steps,
    get_stop_values,
    input_fields,
)


st.set_page_config(page_title="Numerical Methods Project", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(34, 211, 238, 0.18), transparent 34%),
            radial-gradient(circle at top right, rgba(167, 139, 250, 0.16), transparent 30%),
            linear-gradient(135deg, #070B14 0%, #0B1220 100%);
        color: #F8FAFC;
    }
    header[data-testid="stHeader"] {
        background: transparent;
    }
    .block-container {
        max-width: 880px;
        margin-left: auto;
        margin-right: auto;
        padding-top: 5rem;
        padding-bottom: 3rem;
    }
    #MainMenu, footer {
        visibility: hidden;
    }
    .badge {
        display: inline-block;
        background: #22D3EE;
        color: #082F49;
        font-weight: 800;
        letter-spacing: 0.08em;
        padding: 0.28rem 0.65rem;
        border-radius: 999px;
        font-size: 0.78rem;
    }
    .dots {
        float: right;
        color: #A78BFA;
        font-weight: 800;
        letter-spacing: 0.35rem;
        padding-top: 0.25rem;
    }
    .subtitle {
        color: #94A3B8;
        margin-top: -0.6rem;
        margin-bottom: 1.2rem;
    }
    div.stButton > button {
        width: 100%;
        background: #111C30;
        color: #F8FAFC;
        border: 1px solid #1E3A5F;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        font-weight: 700;
        text-align: left;
    }
    div.stButton > button:hover {
        background: #12324A;
        border-color: #22D3EE;
        color: #F8FAFC;
    }
    div.stButton > button[kind="primary"] {
        background: #0891B2;
        border-color: #22D3EE;
        color: white;
        text-align: center;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #06B6D4;
        border-color: #67E8F9;
        color: white;
    }
    input, textarea {
        background: #0B1220 !important;
        color: #F8FAFC !important;
        border-color: #1E3A5F !important;
    }
    label[data-testid="stWidgetLabel"] p,
    div[data-testid="stTextInput"] label p,
    div[data-testid="stTextArea"] label p {
        color: #CBD5E1 !important;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def empty_data():
    return {"group": "", "method": "", "model": "", "inputs": {}, "stop_choice": "", "stop_values": {}}


def init_state():
    if "data" not in st.session_state:
        st.session_state.data = empty_data()
    if "step_index" not in st.session_state:
        st.session_state.step_index = 0


def clear_widget_values():
    for key in list(st.session_state.keys()):
        if key.startswith("input_") or key.startswith("stop_"):
            del st.session_state[key]


def steps():
    return get_steps(st.session_state.data)


def current_step():
    return steps()[st.session_state.step_index]


def save_inputs():
    data = st.session_state.data
    for key, _label in input_fields(final_method(data)):
        data["inputs"][key] = st.session_state.get(f"input_{key}", "")


def save_stop_values():
    data = st.session_state.data
    for key in ("iterations", "tolerance", "max_iterations"):
        widget_key = f"stop_{key}"
        if widget_key in st.session_state:
            data["stop_values"][key] = st.session_state[widget_key]


def missing_inputs():
    data = st.session_state.data
    missing = []
    for key, label in input_fields(final_method(data)):
        if key in ("df", "predict"):
            continue
        if not data["inputs"].get(key, "").strip():
            missing.append(label)
    return missing


def header(title, subtitle):
    dots = " ".join("●" if i == st.session_state.step_index else "○" for i in range(len(steps())))
    st.markdown(f'<span class="badge">MATH 3</span><span class="dots">{dots}</span>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<p class="subtitle">{subtitle}</p>', unsafe_allow_html=True)


def choice_buttons(options, on_choose, key_prefix):
    for index, option in enumerate(options, start=1):
        if st.button(f"{index}.  {option}", key=f"{key_prefix}_{index}", use_container_width=True):
            on_choose(option)
            st.rerun()


def choose_group(group):
    data = st.session_state.data
    if group != data.get("group"):
        data.update({"method": "", "model": "", "inputs": {}, "stop_choice": "", "stop_values": {}})
        clear_widget_values()
    data["group"] = group
    st.session_state.step_index = 1


def choose_submethod(method):
    data = st.session_state.data
    if method != data.get("method"):
        data.update({"model": "", "inputs": {}, "stop_choice": "", "stop_values": {}})
        clear_widget_values()
    data["method"] = method
    st.session_state.step_index += 1


def choose_model(model):
    st.session_state.data["model"] = model
    st.session_state.step_index += 1


def go_back():
    step = current_step()
    if step == "inputs":
        save_inputs()
    if step == "stopping":
        save_stop_values()
    st.session_state.step_index -= 1
    st.rerun()


def next_from_inputs():
    save_inputs()
    missing = missing_inputs()
    if missing:
        st.error("Enter: " + ", ".join(missing))
        return
    st.session_state.step_index += 1
    st.rerun()


def choose_stop(choice):
    save_stop_values()
    st.session_state.data["stop_choice"] = choice
    st.rerun()


def run_from_stopping():
    save_stop_values()
    try:
        get_stop_values(st.session_state.data)
    except Exception as error:
        st.error(str(error))
        return
    st.session_state.step_index += 1
    st.rerun()


def start_over():
    st.session_state.data = empty_data()
    st.session_state.step_index = 0
    clear_widget_values()
    st.rerun()


def navigation():
    step = current_step()
    left, _middle, right = st.columns([1, 2, 1])
    with left:
        if st.session_state.step_index > 0:
            if st.button("Back", key="nav_back", use_container_width=True):
                go_back()
    with right:
        if step == "inputs":
            label = "Run" if st.session_state.data.get("group") == "Regression & Non-Regression" else "Next"
            if st.button(label, key="nav_next", type="primary", use_container_width=True):
                next_from_inputs()
        elif step == "stopping":
            if st.button("Run", key="nav_run", type="primary", use_container_width=True):
                run_from_stopping()
        elif step == "result":
            if st.button("Start over", key="nav_start_over", type="primary", use_container_width=True):
                start_over()


init_state()
step = current_step()
data = st.session_state.data

if step == "group":
    header("Choose a method", "Pick one method to start.")
    choice_buttons(GROUPS, choose_group, "group")

elif step == "submethod":
    header("Choose one", "Pick the exact method you want to use.")
    choice_buttons(SUBMETHODS[data["group"]], choose_submethod, "submethod")

elif step == "model":
    header("Choose the nonlinear model", "Pick the curve model for the data.")
    choice_buttons(NONLINEAR_MODELS, choose_model, "model")

elif step == "inputs":
    header("Enter the data", "Only the values needed for this method are shown.")
    for key, label in input_fields(final_method(data)):
        value = data["inputs"].get(key, "")
        if key == "A":
            st.text_area(label, value=value, key=f"input_{key}", height=130)
        else:
            st.text_input(label, value=value, key=f"input_{key}")

elif step == "stopping":
    header("How should it stop?", "Choose the stopping rule, then press Run.")
    options = [
        ("iterations", "I will enter the number of iterations"),
        ("tolerance", "I will enter a tolerance"),
        ("default", "Use default until f(x) is near zero"),
    ]
    if final_method(data) in ("Jacobi", "Gauss-Seidel"):
        options[2] = ("default", "Use default until the residual is near zero")

    for value, label in options:
        selected = data.get("stop_choice") == value
        text = f"✓  {label}" if selected else label
        if st.button(text, key=f"stop_choice_{value}", type="primary" if selected else "secondary", use_container_width=True):
            choose_stop(value)

    choice = data.get("stop_choice", "")
    if choice == "iterations":
        st.text_input("Number of iterations", value=data["stop_values"].get("iterations", ""), key="stop_iterations")
    elif choice == "tolerance":
        st.text_input("Tolerance", value=data["stop_values"].get("tolerance", ""), key="stop_tolerance")
        st.text_input("Max iterations", value=data["stop_values"].get("max_iterations", ""), key="stop_max_iterations")
    elif choice == "default":
        if final_method(data) in ("Jacobi", "Gauss-Seidel"):
            st.info("It will stop when the residual is very close to zero.")
        else:
            st.info("It will stop when f(x) is very close to zero.")

else:
    header("Result", "Here is the final answer and the iteration table.")
    try:
        st.code(calculate_result(data), language="text")
    except Exception as error:
        st.error(str(error))

navigation()
