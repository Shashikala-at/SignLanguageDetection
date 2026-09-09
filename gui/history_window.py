
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# -------------------------------------------------
# History File
# -------------------------------------------------

HISTORY_FILE = "logs/history.csv"


# -------------------------------------------------
# Load History
# -------------------------------------------------

def load_history(tree):

    # Clear previous rows
    for item in tree.get_children():
        tree.delete(item)

    print("Reading:", os.path.abspath(HISTORY_FILE))

    if not os.path.exists(HISTORY_FILE):
        print("History file not found!")
        return

    with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        # Skip header
        next(reader, None)

        for row in reader:

            print("Row:", row)

            if len(row) == 3:
                tree.insert("", "end", values=row)


# -------------------------------------------------
# Clear History
# -------------------------------------------------

def clear_history(tree):

    answer = messagebox.askyesno(
        "Clear History",
        "Are you sure you want to clear all history?"
    )

    if not answer:
        return

    with open(HISTORY_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Sign",
            "Confidence"
        ])

    load_history(tree)


# -------------------------------------------------
# Open History Window
# -------------------------------------------------

def open_history_window():

    history = tk.Toplevel()

    history.title("Prediction History")

    history.geometry("900x500")

    history.resizable(False, False)

    # -------------------------
    # Title
    # -------------------------

    tk.Label(
        history,
        text="Prediction History",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    # -------------------------
    # Table
    # -------------------------

    columns = (
        "Time",
        "Sign",
        "Confidence"
    )

    tree = ttk.Treeview(
        history,
        columns=columns,
        show="headings",
        height=16
    )

    tree.heading("Time", text="Time")
    tree.heading("Sign", text="Detected Sign")
    tree.heading("Confidence", text="Confidence")

    tree.column("Time", width=320)
    tree.column("Sign", width=250)
    tree.column("Confidence", width=150)

    tree.pack(
        fill="both",
        expand=True,
        padx=15
    )

    # Load CSV
    load_history(tree)

    # -------------------------
    # Buttons
    # -------------------------

    button_frame = tk.Frame(history)

    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="Refresh",
        width=15,
        command=lambda: load_history(tree)
    ).grid(
        row=0,
        column=0,
        padx=10
    )

    tk.Button(
        button_frame,
        text="Clear History",
        width=15,
        command=lambda: clear_history(tree)
    ).grid(
        row=0,
        column=1,
        padx=10
    )

    tk.Button(
        button_frame,
        text="Close",
        width=15,
        command=history.destroy
    ).grid(
        row=0,
        column=2,
        padx=10)
