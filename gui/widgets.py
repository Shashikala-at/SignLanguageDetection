import tkinter as tk
from gui import styles


def create_button(parent, text, command):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=styles.BUTTON_FONT,
        bg=styles.BUTTON,
        fg=styles.BUTTON_TEXT,
        activebackground=styles.BUTTON_HOVER,
        activeforeground="white",
        relief="flat",
        bd=0,
        width=22,
        height=1,
        cursor="hand2"
    )

    # Mouse Hover Effects
    def on_enter(event):
        button.config(bg=styles.BUTTON_HOVER)

    def on_leave(event):
        button.config(bg=styles.BUTTON)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button