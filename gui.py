# ملف الـ GUI مسؤول بس عن الشكل والتفاعل مع المستخدم.
# الحسابات المشتركة موجودة في core.py، وملفات الطرق فيها المعادلات نفسها.
# الواجهة ماشية خطوة خطوة: نختار الطريقة، بعدين البيانات، بعدين شرط التوقف.
import tkinter as tk
from tkinter import messagebox, ttk

from core import (
    GROUPS,
    NONLINEAR_MODELS,
    SUBMETHODS,
    calculate_result,
    final_method,
    get_steps,
    get_stop_values,
    input_fields,
    required_text,
)


# ألوان الواجهة: تصميم غامق بسيط مع لمسة سماوية وبنفسجية.
APP_BG = "#070B14"
CARD_BG = "#0F172A"
TEXT_COLOR = "#F8FAFC"
MUTED_COLOR = "#94A3B8"
BORDER_COLOR = "#1E3A5F"
PRIMARY_COLOR = "#0891B2"
PRIMARY_ACTIVE = "#06B6D4"
ACCENT_COLOR = "#22D3EE"
ACCENT2_COLOR = "#A78BFA"
CHOICE_BG = "#111C30"
CHOICE_ACTIVE = "#12324A"
INPUT_BG = "#0B1220"
OUTPUT_BG = "#050816"
OUTPUT_FG = "#A7F3D0"

class Wizard:
    def __init__(self, root):
        self.root = root
        self.data = {"group": "", "method": "", "model": "", "inputs": {}, "stop_choice": "", "stop_values": {}}
        self.step_index = 0
        self.entries = {}
        self.texts = {}
        self.stop_entries = {}

        self.container = tk.Frame(root, bg=APP_BG, padx=22, pady=22)
        self.container.pack(fill="both", expand=True)
        self.show_step()

    def steps(self):
        return get_steps(self.data)

    def current_step(self):
        return self.steps()[self.step_index]

    def clear(self):
        for widget in self.container.winfo_children():
            widget.destroy()
        self.entries = {}
        self.texts = {}
        self.stop_entries = {}

    def add_header(self, content, title, subtitle=""):
        top = tk.Frame(content, bg=CARD_BG)
        top.pack(fill="x", pady=(0, 10))
        tk.Label(top, text="MATH 3", bg=ACCENT_COLOR, fg="#082F49", font=("Segoe UI", 10, "bold"), padx=10, pady=4).pack(side="left")
        dots = "  ".join("●" if i == self.step_index else "○" for i in range(len(self.steps())))
        tk.Label(top, text=dots, bg=CARD_BG, fg=ACCENT2_COLOR, font=("Segoe UI", 12, "bold")).pack(side="right")
        tk.Label(content, text=title, bg=CARD_BG, fg=TEXT_COLOR, font=("Segoe UI", 22, "bold")).pack(anchor="w", pady=(2, 4))
        if subtitle:
            tk.Label(content, text=subtitle, bg=CARD_BG, fg=MUTED_COLOR, font=("Segoe UI", 11)).pack(anchor="w", pady=(0, 14))

    def add_hover(self, button, normal_bg, hover_bg):
        button.bind("<Enter>", lambda event: button.config(bg=hover_bg))
        button.bind("<Leave>", lambda event: button.config(bg=normal_bg))

    def make_button(self, parent, text, command, primary=False):
        if primary:
            button = tk.Button(parent, text=text, command=command, bg=PRIMARY_COLOR, fg="white", activebackground=PRIMARY_ACTIVE, activeforeground="white", relief="flat", bd=0, font=("Segoe UI", 11, "bold"), padx=20, pady=10, cursor="hand2")
            self.add_hover(button, PRIMARY_COLOR, PRIMARY_ACTIVE)
            return button
        button = tk.Button(parent, text=text, command=command, bg=CHOICE_BG, fg=TEXT_COLOR, activebackground=CHOICE_ACTIVE, activeforeground=TEXT_COLOR, relief="solid", bd=1, font=("Segoe UI", 11), padx=16, pady=9, cursor="hand2")
        self.add_hover(button, CHOICE_BG, CHOICE_ACTIVE)
        return button

    def add_buttons(self, buttons):
        if self.step_index > 0:
            self.make_button(buttons, "Back", self.go_back).pack(side="left")
        step = self.current_step()
        if step == "result":
            self.make_button(buttons, "Start over", self.start_over, primary=True).pack(side="right")
        elif step == "inputs":
            text = "Run" if self.data.get("group") == "Regression & Non-Regression" else "Next"
            self.make_button(buttons, text, self.go_next, primary=True).pack(side="right")
        elif step == "stopping":
            self.make_button(buttons, "Run", self.go_next, primary=True).pack(side="right")

    def show_step(self):
        self.clear()
        tk.Frame(self.container, bg=ACCENT_COLOR, height=5).pack(fill="x")
        content = tk.Frame(self.container, bg=CARD_BG, bd=1, relief="solid", highlightbackground=BORDER_COLOR, highlightthickness=1, padx=22, pady=20)
        content.pack(fill="both", expand=True)
        buttons = tk.Frame(self.container, bg=APP_BG)
        buttons.pack(fill="x", pady=(14, 0))

        step = self.current_step()
        if step == "group":
            self.build_group(content)
        elif step == "submethod":
            self.build_submethod(content)
        elif step == "model":
            self.build_model(content)
        elif step == "inputs":
            self.build_inputs(content)
        elif step == "stopping":
            self.build_stopping(content)
        else:
            self.build_result(content)

        self.add_buttons(buttons)

    def build_choice_buttons(self, content, title, subtitle, options, command):
        # الاختيارات أزرار عادية: تدوس على الاختيار فيروح للخطوة اللي بعدها.
        self.add_header(content, title, subtitle)
        for index, option in enumerate(options, start=1):
            button = tk.Button(content, text=f"{index}.  {option}", command=lambda value=option: command(value), bg=CHOICE_BG, fg=TEXT_COLOR, activebackground=CHOICE_ACTIVE, activeforeground=TEXT_COLOR, relief="solid", bd=1, font=("Segoe UI", 12, "bold"), pady=13, cursor="hand2", anchor="w", padx=16)
            self.add_hover(button, CHOICE_BG, CHOICE_ACTIVE)
            button.pack(fill="x", pady=6)

    def choose_group(self, group):
        if group != self.data.get("group"):
            self.data.update({"method": "", "model": "", "inputs": {}, "stop_choice": "", "stop_values": {}})
        self.data["group"] = group
        self.step_index = 1
        self.show_step()

    def choose_submethod(self, method):
        if method != self.data.get("method"):
            self.data.update({"model": "", "inputs": {}, "stop_choice": "", "stop_values": {}})
        self.data["method"] = method
        self.step_index += 1
        self.show_step()

    def choose_model(self, model):
        self.data["model"] = model
        self.step_index += 1
        self.show_step()

    def build_group(self, content):
        self.build_choice_buttons(content, "Choose a method", "Pick one method to start.", GROUPS, self.choose_group)

    def build_submethod(self, content):
        group = self.data.get("group", "")
        self.build_choice_buttons(content, "Choose one", "Pick the exact method you want to use.", SUBMETHODS[group], self.choose_submethod)

    def build_model(self, content):
        self.build_choice_buttons(content, "Choose the nonlinear model", "Pick the curve model for the data.", NONLINEAR_MODELS, self.choose_model)

    def build_inputs(self, content):
        method = final_method(self.data)
        self.add_header(content, "Enter the data", "Only the values needed for this method are shown.")
        for key, label in input_fields(method):
            tk.Label(content, text=label, bg=CARD_BG, fg=TEXT_COLOR, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(10, 3))
            if key == "A":
                text = tk.Text(content, height=5, font=("Consolas", 10), bg=INPUT_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, relief="solid", bd=1, highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_COLOR, highlightthickness=1)
                text.insert(tk.END, self.data["inputs"].get(key, ""))
                text.pack(fill="x")
                self.texts[key] = text
            else:
                entry = tk.Entry(content, font=("Segoe UI", 11), bg=INPUT_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, relief="solid", bd=1, highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_COLOR, highlightthickness=1)
                entry.insert(0, self.data["inputs"].get(key, ""))
                entry.pack(fill="x", ipady=6)
                self.entries[key] = entry

    def save_stop_entries(self):
        for key, entry in self.stop_entries.items():
            self.data["stop_values"][key] = entry.get()

    def build_stop_fields(self):
        self.save_stop_entries()
        for widget in self.stop_fields_frame.winfo_children():
            widget.destroy()
        self.stop_entries = {}
        choice = self.data.get("stop_choice", "")

        if choice == "iterations":
            fields = [("iterations", "Number of iterations")]
        elif choice == "tolerance":
            fields = [("tolerance", "Tolerance"), ("max_iterations", "Max iterations")]
        elif choice == "default":
            if final_method(self.data) in ("Jacobi", "Gauss-Seidel"):
                text = "It will stop when the residual is very close to zero."
            else:
                text = "It will stop when f(x) is very close to zero."
            tk.Label(self.stop_fields_frame, text=text, bg=CARD_BG, fg=MUTED_COLOR, font=("Segoe UI", 11)).pack(anchor="w", pady=6)
            return
        else:
            return

        for key, label in fields:
            tk.Label(self.stop_fields_frame, text=label, bg=CARD_BG, fg=TEXT_COLOR, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(10, 3))
            entry = tk.Entry(self.stop_fields_frame, font=("Segoe UI", 11), bg=INPUT_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, relief="solid", bd=1, highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_COLOR, highlightthickness=1)
            entry.insert(0, self.data["stop_values"].get(key, ""))
            entry.pack(fill="x", ipady=6)
            self.stop_entries[key] = entry

    def choose_stop(self, choice):
        self.save_stop_entries()
        self.data["stop_choice"] = choice
        self.show_step()

    def build_stopping(self, content):
        self.add_header(content, "How should it stop?", "Choose the stopping rule, then press Run.")
        options = [
            ("iterations", "I will enter the number of iterations"),
            ("tolerance", "I will enter a tolerance"),
            ("default", "Use default until f(x) is near zero"),
        ]
        if final_method(self.data) in ("Jacobi", "Gauss-Seidel"):
            options[2] = ("default", "Use default until the residual is near zero")
        for value, label in options:
            selected = self.data.get("stop_choice") == value
            bg = PRIMARY_COLOR if selected else CHOICE_BG
            fg = "white" if selected else TEXT_COLOR
            active_bg = PRIMARY_ACTIVE if selected else CHOICE_ACTIVE
            button = tk.Button(content, text=label, command=lambda v=value: self.choose_stop(v), bg=bg, fg=fg, activebackground=active_bg, activeforeground=fg, relief="solid", bd=1, font=("Segoe UI", 12, "bold"), pady=13, cursor="hand2", anchor="w", padx=16)
            self.add_hover(button, bg, active_bg)
            button.pack(fill="x", pady=6)
        self.stop_fields_frame = tk.Frame(content, bg=CARD_BG)
        self.stop_fields_frame.pack(fill="x")
        self.build_stop_fields()

    def build_result(self, content):
        self.add_header(content, "Result", "Here is the final answer and the iteration table.")
        output = tk.Text(content, height=20, font=("Consolas", 10), bg=OUTPUT_BG, fg=OUTPUT_FG, insertbackground=OUTPUT_FG, relief="solid", bd=1, highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_COLOR, highlightthickness=1)
        output.pack(fill="both", expand=True)
        try:
            text = calculate_result(self.data)
        except Exception as error:
            text = f"Error: {error}"
        output.insert(tk.END, text)

    def save_current_step(self, validate=True):
        step = self.current_step()
        if step in ("group", "submethod", "model"):
            return
        elif step == "inputs":
            for key, entry in self.entries.items():
                self.data["inputs"][key] = entry.get()
            for key, text in self.texts.items():
                self.data["inputs"][key] = text.get("1.0", tk.END).strip()
            if validate:
                for key, label in input_fields(final_method(self.data)):
                    if key not in ("predict", "df"):
                        required_text(self.data["inputs"], key, label)
        elif step == "stopping":
            self.save_stop_entries()
            if validate:
                get_stop_values(self.data)

    def go_next(self):
        try:
            self.save_current_step(validate=True)
            self.step_index += 1
            self.show_step()
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def go_back(self):
        self.save_current_step(validate=False)
        self.step_index -= 1
        self.show_step()

    def start_over(self):
        self.data = {"group": "", "method": "", "model": "", "inputs": {}, "stop_choice": "", "stop_values": {}}
        self.step_index = 0
        self.show_step()


def run_ui():
    root = tk.Tk()
    root.title("Numerical Methods Project")
    root.geometry("820x620")
    root.minsize(720, 540)
    root.configure(bg=APP_BG)
    Wizard(root)
    root.mainloop()


if __name__ == "__main__":
    run_ui()
