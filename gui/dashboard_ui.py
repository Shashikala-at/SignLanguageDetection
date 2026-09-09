import tkinter as tk
from tkinter import ttk
from gui import styles


def create_right_panel(parent):

    panel = tk.Frame(
        parent,
        bg=styles.PANEL,
        width=360
    )

    panel.pack(
        side="right",
        fill="y",
        padx=20,
        pady=20
    )

    # -------------------------
    # Prediction
    # -------------------------
    tk.Label(
        panel,
        text="Prediction",
        font=styles.HEADING_FONT,
        bg=styles.PANEL,
        fg=styles.TEXT
    ).pack(pady=(20, 5))

    prediction = tk.Label(
        panel,
        text="No Sign",
        font=("Segoe UI", 22, "bold"),
        bg=styles.PANEL,
        fg=styles.GREEN
    )

    prediction.pack()

    # -------------------------
    # Confidence
    # -------------------------
    tk.Label(
        panel,
        text="Confidence",
        font=styles.HEADING_FONT,
        bg=styles.PANEL,
        fg=styles.TEXT
    ).pack(pady=(20, 5))

    confidence = tk.Label(
        panel,
        text="0%",
        font=("Segoe UI", 18),
        bg=styles.PANEL,
        fg=styles.CYAN
    )

    confidence.pack()

    progress = ttk.Progressbar(
        panel,
        orient="horizontal",
        length=250,
        mode="determinate"
    )

    progress.pack(pady=10)

    # -------------------------
    # Camera Status
    # -------------------------
    tk.Label(
        panel,
        text="Camera Status",
        font=styles.HEADING_FONT,
        bg=styles.PANEL,
        fg=styles.TEXT
    ).pack(pady=(15, 5))

    status = tk.Label(
        panel,
        text="🟢 Connected",
        font=("Segoe UI", 13, "bold"),
        fg=styles.GREEN,
        bg=styles.PANEL
    )

    status.pack()

    # -------------------------
    # Date & Time
    # -------------------------
    clock = tk.Label(
        panel,
        text="",
        font=("Segoe UI", 12),
        bg=styles.PANEL,
        fg=styles.SUBTEXT
    )

    clock.pack(pady=15)

    # -------------------------
    # Sentence
    # -------------------------
    tk.Label(
        panel,
        text="Sentence",
        font=styles.HEADING_FONT,
        bg=styles.PANEL,
        fg=styles.TEXT
    ).pack()

    sentence = tk.Label(
        panel,
        text="",
        wraplength=300,
        justify="left",
        font=("Segoe UI", 15),
        bg=styles.PANEL,
        fg=styles.YELLOW
    )

    sentence.pack(padx=10, pady=10)

    return {
        "panel": panel,
        "prediction": prediction,
        "confidence": confidence,
        "progress": progress,
        "status": status,
        "clock": clock,
        "sentence": sentence
    }