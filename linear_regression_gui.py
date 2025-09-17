import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random, csv

file_name = None
data_sources = []
a = 0
b = 0

def update_graph():
    global ax, fig, canvas, a, b
    x_data, y_data = [], []

    for i in range(1, len(data_sources)):
        x_data.append(float(data_sources[i][0]))
        y_data.append(float(data_sources[i][1]))

    ax.clear()
    ax.scatter(x_data, y_data, marker="o", color="blue", label="Data")
    ax.set_xlabel(data_sources[0][0])
    ax.set_ylabel(data_sources[0][1])
    ax.set_title("Linear Regression")

    sigma_x = sigma_y = sigma_x2 = sigma_xy = 0
    n = len(x_data)

    for i in range(n):
        sigma_x += x_data[i]
        sigma_y += y_data[i]
        sigma_x2 += x_data[i] ** 2
        sigma_xy += x_data[i] * y_data[i]

    b = ((n * sigma_xy) - (sigma_x * sigma_y)) / ((n * sigma_x2) - (sigma_x ** 2))
    a = (sigma_y - (b * sigma_x)) / n

    y_predict = [a + (b * x) for x in x_data]
    ax.plot(x_data, y_predict, color="red", label="Garis regresi")

    ax.legend()
    canvas.draw()

def open_file():
    global file_name, data_sources
    file_name = filedialog.askopenfilename(
        title="Pilih CSV file", filetypes=[("CSV File", "*.csv")]
    )
    if not file_name:
        return

    data_sources.clear()
    with open(file_name, mode="r") as file:
        csv_file = csv.reader(file)
        for row in csv_file:
            data_sources.append(row)

    messagebox.showinfo("File Loaded", f"Berhasil membuka {file_name}")

def save_file():
    global fig
    file_name = filedialog.asksaveasfilename(
        defaultextension=".png",
        title="Simpan sebagai",filetypes=[("PNG","*png")]
    )
    print(file_name)
    if not file_name:
        return
    fig.savefig(file_name)

def predict_value():
    global a, b
    try:
        x_val = float(entry_x.get())
        y_val = a + b * x_val
        messagebox.showinfo("Hasil Prediksi", f"Untuk X = {x_val}\nY ≈ {y_val:.2f}")
    except ValueError:
        messagebox.showwarning("Input Error", "Masukkan angka valid untuk X!")

def close_window():
    root.destroy()
    exit()

root = tk.Tk()
root.title("Linear Regression Viewer")
root.geometry("800x600")

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)
file_menu = tk.Menu(menu_bar, tearoff=False)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Open File", command=open_file)
file_menu.add_separator()
file_menu.add_command(label="Quit", command=close_window)

graph_frame = ttk.Frame(root, padding=10)
graph_frame.grid(row=0, column=0, sticky="nsew")

fig, ax = plt.subplots(figsize=(5, 3))
x_data = list(range(10))
y_data = [random.randint(0, 10) for _ in range(10)]
ax.plot(x_data, y_data, marker="o", color="blue")
ax.set_title("Linear Regresi")
ax.set_xlabel("x")
ax.set_ylabel("y")

canvas = FigureCanvasTkAgg(fig, master=graph_frame)
canvas_widget = canvas.get_tk_widget()
canvas_widget.pack(fill=tk.BOTH, expand=True)
canvas.draw()

input_frame = ttk.LabelFrame(root, text="Kontrol", padding=10)
input_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)

view_button = ttk.Button(input_frame, text="Load Graph", command=update_graph)
view_button.grid(row=0, column=0, padx=5, pady=5)

ttk.Label(input_frame, text="Prediksi X:").grid(row=1, column=0, padx=5, pady=5)
entry_x = ttk.Entry(input_frame, width=15)
entry_x.grid(row=1, column=1, padx=5, pady=5)

predict_button = ttk.Button(input_frame, text="Prediksi!", command=predict_value)
predict_button.grid(row=1, column=2, padx=5, pady=5)

save_button = ttk.Button(input_frame,text="Simpan graph", command=save_file)
save_button.grid(row=2,column=0,padx=5,pady=5)

root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

root.protocol("WM_DELETE_WINDOW", close_window)
root.mainloop()
