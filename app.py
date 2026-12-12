import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import joblib
import csv
from datetime import datetime

# Load model + vectorizer
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

HISTORY_FILE = "history.csv"

# Ensure history file exists
with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if f.tell() == 0:
        writer.writerow(["Date", "Message", "Result"])

# --- Center Window Function ---
def center_window(win, width=700, height=500):
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

# --- Main Window ---
root = tk.Tk()
root.title("Spam Detection App")
center_window(root)

root.configure(bg="#ecf0f3")
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# Frames
main_frame = tk.Frame(root, bg="#ecf0f3")
check_frame = tk.Frame(root, bg="#ecf0f3")
history_frame = tk.Frame(root, bg="#ecf0f3")

for frame in (main_frame, check_frame, history_frame):
    frame.grid(row=0, column=0, sticky="nsew")

def show_frame(frame):
    frame.tkraise()
    if frame == check_frame:
        entry.delete(0, tk.END)  # clear text field when re-entering

# --- Main Menu ---
title = tk.Label(main_frame, text="📩 Spam Detection", font=("Helvetica", 22, "bold"),
                 bg="#ecf0f3", fg="#333")
title.pack(pady=(30, 20))

tk.Button(main_frame, text="Check Spam", font=("Helvetica", 14, "bold"),
          bg="#e0e5ec", command=lambda: show_frame(check_frame)).pack(pady=15)

tk.Button(main_frame, text="History", font=("Helvetica", 14, "bold"),
          bg="#e0e5ec", command=lambda: show_frame(history_frame)).pack(pady=15)

# --- Check Spam Frame ---
tk.Label(check_frame, text="Enter message:", font=("Helvetica", 16, "bold"),
         bg="#ecf0f3", fg="#333").pack(pady=(30, 10))

entry = tk.Entry(check_frame, width=50, font=("Helvetica", 12))
entry.pack(pady=5)

result_label = tk.Label(check_frame, text="Result: ", font=("Helvetica", 14, "bold"),
                        bg="#ecf0f3", fg="#333")
result_label.pack(pady=10)

def check_spam():
    text = entry.get()
    if not text.strip():
        result_label.config(text="Result: Please enter a message", fg="orange")
        return
    X_new = vectorizer.transform([text])
    prediction = model.predict(X_new)[0]
    result = "Spam" if prediction == 1 else "Ham"
    result_label.config(text=f"Result: {result}",
                        fg="#ff4d4d" if result == "Spam" else "#4CAF50")

    # Save to history
    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), text, result])

tk.Button(check_frame, text="Check Spam", font=("Helvetica", 12, "bold"),
          bg="#e0e5ec", command=check_spam).pack(pady=10)

tk.Button(check_frame, text="Back", font=("Helvetica", 12),
          bg="#e0e5ec", command=lambda: show_frame(main_frame)).pack(pady=10)

# --- History Frame ---
tk.Label(history_frame, text="History", font=("Helvetica", 18, "bold"),
         bg="#ecf0f3", fg="#333").pack(pady=(30, 10))

# Frame for table + scrollbar
table_frame = tk.Frame(history_frame, bg="#ecf0f3")
table_frame.pack(expand=True, fill="both", padx=20, pady=10)

# Scrollbar
scrollbar = tk.Scrollbar(table_frame)
scrollbar.pack(side="right", fill="y")

# Treeview for tabular history
history_table = ttk.Treeview(table_frame, columns=("Date","Result","Message"), show="headings", yscrollcommand=scrollbar.set)
history_table.heading("Date", text="Date")
history_table.heading("Result", text="Result")
history_table.heading("Message", text="Message")

history_table.column("Date", width=180, anchor="center")
history_table.column("Result", width=80, anchor="center")
history_table.column("Message", width=400, anchor="w")

history_table.pack(expand=True, fill="both")
scrollbar.config(command=history_table.yview)

def load_history():
    for row in history_table.get_children():
        history_table.delete(row)
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            history_table.insert("", "end", values=(row[0], row[2], row[1]))

def clear_history():
    with open(HISTORY_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Message", "Result"])
    load_history()
    messagebox.showinfo("History Cleared", "All history has been cleared.")

def export_history():
    file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV files","*.csv")],
                                             title="Save History As")
    if file_path:
        with open(HISTORY_FILE, "r", encoding="utf-8") as src, open(file_path, "w", newline="", encoding="utf-8") as dest:
            dest.write(src.read())
        messagebox.showinfo("Export Successful", f"History exported to {file_path}")

# Buttons
btn_frame = tk.Frame(history_frame, bg="#ecf0f3")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Refresh", font=("Helvetica", 12),
          bg="#e0e5ec", command=load_history).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Clear History", font=("Helvetica", 12),
          bg="#e0e5ec", command=clear_history).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Export History", font=("Helvetica", 12),
          bg="#e0e5ec", command=export_history).grid(row=0, column=2, padx=5)

tk.Button(history_frame, text="Back", font=("Helvetica", 12),
          bg="#e0e5ec", command=lambda: show_frame(main_frame)).pack(pady=5)

# Start with main menu
show_frame(main_frame)
root.mainloop()
