import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# -----------------------------
# Global Variables
# -----------------------------
character_count = 0

# -----------------------------
# Save Logs
# -----------------------------
def save_logs():

    content = log_text.get("1.0", tk.END)

    with open(
        "keystroke_logs.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(content)

    messagebox.showinfo(
        "Saved",
        "Logs saved successfully!"
    )


# -----------------------------
# Clear Logs
# -----------------------------
def clear_logs():

    global character_count

    log_text.delete("1.0", tk.END)

    character_count = 0

    stats_label.config(
        text="Characters Typed: 0"
    )


# -----------------------------
# Key Capture Function
# -----------------------------
def log_key(event):

    global character_count

    key = event.keysym

    timestamp = datetime.now().strftime("%H:%M:%S")

    log_text.insert(
        tk.END,
        f"[{timestamp}] Key Pressed: {key}\n"
    )

    log_text.see(tk.END)

    character_count += 1

    stats_label.config(
        text=f"Characters Typed: {character_count}"
    )


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()

root.title("Keystroke Logger Simulator Pro")
root.geometry("900x650")
root.configure(bg="#0f172a")

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="⌨️ Keystroke Logger Simulator Pro",
    font=("Segoe UI", 22, "bold"),
    bg="#0f172a",
    fg="white"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Logs keys typed inside this application",
    font=("Segoe UI", 11),
    bg="#0f172a",
    fg="#94a3b8"
)

subtitle.pack()

# -----------------------------
# Log Area
# -----------------------------
log_text = tk.Text(
    root,
    height=20,
    width=90,
    font=("Consolas", 11),
    bg="#1e293b",
    fg="white",
    insertbackground="white"
)

log_text.pack(pady=20)

# -----------------------------
# Statistics
# -----------------------------
stats_label = tk.Label(
    root,
    text="Characters Typed: 0",
    font=("Segoe UI", 12, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)

stats_label.pack()

# -----------------------------
# Buttons
# -----------------------------
button_frame = tk.Frame(
    root,
    bg="#0f172a"
)

button_frame.pack(pady=15)

save_btn = tk.Button(
    button_frame,
    text="💾 Save Logs",
    command=save_logs,
    font=("Segoe UI", 10),
    width=15
)

save_btn.grid(
    row=0,
    column=0,
    padx=10
)

clear_btn = tk.Button(
    button_frame,
    text="🗑 Clear Logs",
    command=clear_logs,
    font=("Segoe UI", 10),
    width=15
)

clear_btn.grid(
    row=0,
    column=1,
    padx=10
)

# -----------------------------
# Footer
# -----------------------------
footer = tk.Label(
    root,
    text="Developed using Python & Tkinter",
    font=("Segoe UI", 10),
    bg="#0f172a",
    fg="#64748b"
)

footer.pack(side="bottom", pady=15)

# -----------------------------
# Bind Keys
# -----------------------------
root.bind("<Key>", log_key)

# -----------------------------
# Run App
# -----------------------------
root.mainloop()