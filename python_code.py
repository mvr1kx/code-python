import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def gen_numbers(N, K, D):
    seq = [i * K for i in range(N)]
    seq = [x for x in seq if x <= 1]

    rounded = [round(x, D) for x in seq]
    rounded_sorted = sorted(rounded, reverse=True)

    if not rounded_sorted:
        return None, None, None

    return seq, rounded_sorted, max(rounded_sorted)

def update_graph():
    if not current_data:
        return

    seq, rounded_sorted, _ = current_data

    if var_graph.get():
        ax.clear()
        ax.plot(rounded_sorted)
        ax.set_title("Graf po zaokrúhlení")
        canvas.draw()
    else:
        ax.clear()
        canvas.draw()

def on_generate():
    global current_data

    try:
        N = int(eN.get())
    except ValueError:
        messagebox.showerror("Chyba", "N musí byť celé číslo.")
        return

    try:
        K = float(eK.get())
    except ValueError:
        messagebox.showerror("Chyba", "K musí byť číslo (float).")
        return

    if K > 1:
        messagebox.showerror("Chyba", "K nesmie byť väčšie ako 1.")
        return

    try:
        D = int(eD.get())
    except ValueError:
        messagebox.showerror("Chyba", "D musí byť celé číslo.")
        return

    seq, rounded_sorted, maximum = gen_numbers(N, K, D)
    if seq is None:
        messagebox.showerror("Chyba", "Nič sa nevygenerovalo.")
        return

    current_data = (seq, rounded_sorted, maximum)

    out.config(state="normal")
    out.delete("1.0", "end")
    out.insert("end", f"Zostupne: {rounded_sorted}\n")
    out.insert("end", f"Max: {maximum}\n")
    out.config(state="disabled")

    update_graph()

root = tk.Tk()
root.title("Generátor")

current_data = None

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(5, weight=1)
root.rowconfigure(6, weight=1)

ttk.Label(root, text="N:").grid(row=0, column=0, sticky="w")
eN = ttk.Entry(root)
eN.grid(row=0, column=1, sticky="ew")

ttk.Label(root, text="K:").grid(row=1, column=0, sticky="w")
eK = ttk.Entry(root)
eK.grid(row=1, column=1, sticky="ew")

ttk.Label(root, text="D:").grid(row=2, column=0, sticky="w")
eD = ttk.Entry(root)
eD.grid(row=2, column=1, sticky="ew")

var_graph = tk.BooleanVar(value=True)
ttk.Checkbutton(root, text="Zobraziť graf", variable=var_graph, command=update_graph).grid(row=3, column=0, columnspan=2)

ttk.Button(root, text="Generovať", command=on_generate).grid(row=4, column=0, columnspan=2, sticky="ew")

out = tk.Text(root, width=40, height=6)
out.grid(row=5, column=0, columnspan=2, sticky="nsew")
out.config(state="disabled")

fig = Figure(figsize=(4, 2.5))
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().grid(row=6, column=0, columnspan=2, sticky="nsew")

root.mainloop()