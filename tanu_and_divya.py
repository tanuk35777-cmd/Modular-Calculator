import tkinter as tk
from tkinter import ttk, messagebox

# =========================
#   CORE MODULAR LOGIC
# =========================
def calculate():
    """Perform modular arithmetic and show result."""
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        m = int(entry_m.get())

        if m == 0:
            messagebox.showerror("Error", "Modulus cannot be zero.")
            return

        op = op_choice.get().strip()
        if op == "+":
            result = (a + b) % m
        elif op == "-":
            result = (a - b) % m
        elif op == "×":
            result = (a * b) % m
        elif op == "^":
            result = pow(a, b, m)
        else:
            messagebox.showerror("Error", "Please select a valid operation.")
            return

        result_value.config(text=str(result), fg=ACCENT)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid integer values.")


# =========================
#   GUI DESIGN
# =========================
root = tk.Tk()
root.title("Modular Calculator")
root.geometry("1000x700")
root.configure(bg="#1E1E2E")  

# Colors
ACCENT = "#89B4FA"   
BG = "#1E1E2E"       
CARD = "#2E2E3E"     
TEXT = "#FFFFFF"     
SUBTEXT = "#B0B0B0"  

# ttk styling
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TLabel",
    background=CARD,
    foreground=TEXT,
    font=("Segoe UI", 18)
)
style.configure(
    "TButton",
    background=ACCENT,
    foreground="white",
    font=("Segoe UI", 16, "bold"),
    padding=10
)
style.configure("TEntry", font=("Segoe UI", 20))
style.configure("TCombobox", font=("Segoe UI", 20))

# =========================
#   HEADER
# =========================
header = tk.Frame(root, bg=BG)
header.pack(pady=40)

title_label = tk.Label(
    header,
    text="Modular Calculator",
    font=("Segoe UI", 40, "bold"),
    fg=ACCENT,
    bg=BG,
)
title_label.pack()

# =========================
#   MAIN FRAME
# =========================
main = tk.Frame(root, bg=CARD, bd=0, relief="flat")
main.pack(padx=100, pady=20, fill="both", expand=True)

def add_input(label_text):
    lbl = ttk.Label(main, text=label_text, background=CARD, foreground=TEXT, font=("Segoe UI", 20))
    lbl.pack(pady=(25, 5))
    entry = ttk.Entry(main, justify="center", width=20)
    entry.pack(pady=(0, 10))
    return entry

entry_a = add_input("Enter a:")
entry_b = add_input("Enter b:")
entry_m = add_input("Modulus m:")

# Operation selection
op_label = ttk.Label(main, text="Select Operation:", background=CARD, foreground=TEXT, font=("Segoe UI", 20))
op_label.pack(pady=(25, 5))

op_choice = ttk.Combobox(
    main,
    values=["+", "-", "×", "^"],
    state="readonly",
    justify="center",
    width=10
)
op_choice.set("+")
op_choice.pack(pady=(0, 25))

# =========================
#   CALCULATE BUTTON
# =========================
calc_btn = tk.Button(
    main,
    text="Calculate",
    command=calculate,
    bg=ACCENT,
    fg="white",
    font=("Segoe UI", 24, "bold"),
    bd=0,
    relief="flat",
    width=16,
    height=1,
    activebackground="#A5C8FF",
)
calc_btn.pack(pady=40)

# =========================
#   RESULT AREA
# =========================
result_frame = tk.Frame(main, bg=CARD)
result_frame.pack(pady=40)

result_text = tk.Label(
    result_frame,
    text="Result:",
    font=("Segoe UI", 26, "bold"),
    bg=CARD,
    fg=TEXT,
)
result_text.pack(side="left", padx=20)

result_value = tk.Label(
    result_frame,
    text="—",
    font=("Segoe UI", 40, "bold"),
    bg=CARD,
    fg=ACCENT,
)
result_value.pack(side="left", padx=20)

# =========================
#   FOOTER
# =========================
footer = tk.Label(
    root,
    text="Made by Tanu and Divya",
    font=("Segoe UI", 14),
    bg=BG,
    fg=SUBTEXT,
)
footer.pack(side="bottom", pady=20)

root.mainloop()
