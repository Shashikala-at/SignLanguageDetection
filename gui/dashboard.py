import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import cv2
from datetime import datetime

from gui import styles
from gui.widgets import create_button
from gui.history_window import open_history_window

from utils.recognizer import recognize
from utils.sentence_builder import SentenceBuilder
from utils.speech import speak

# =====================================================
# MAIN WINDOW
# =====================================================

root = tk.Tk()

root.title("Sign Language Detection & Translation System")

root.geometry("1350x820")

root.configure(bg=styles.BACKGROUND)

root.resizable(False, False)

# =====================================================
# VARIABLES
# =====================================================

sentence = SentenceBuilder()

last_prediction = ""

prediction_count = 0

current_sign = ""

# =====================================================
# TITLE
# =====================================================

title = tk.Label(
    root,
    text="Sign Language Detection & Translation System",
    font=("Arial", 28, "bold"),
    bg=styles.BACKGROUND,
    fg=styles.TEXT
)

title.pack(pady=15)

# =====================================================
# MAIN CONTAINER
# =====================================================

main_frame = tk.Frame(
    root,
    bg=styles.BACKGROUND
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

# =====================================================
# CAMERA FRAME
# =====================================================

camera_frame = tk.LabelFrame(
    main_frame,
    text=" Live Camera ",
    font=("Arial", 18, "bold"),
    bg=styles.BACKGROUND,
    fg=styles.TEXT,
    padx=10,
    pady=10
)

camera_frame.pack(
    side="left",
    padx=10,
    fill="both",
    expand=True
)

camera_label = tk.Label(
    camera_frame,
    bg="black"
)

camera_label.pack()

# =====================================================
# RIGHT PANEL
# =====================================================

right_panel = tk.Frame(
    main_frame,
    bg=styles.PANEL,
    width=340
)

right_panel.pack(
    side="right",
    fill="y",
    padx=15
)

right_panel.pack_propagate(False)

# =====================================================
# PREDICTION
# =====================================================

prediction_title = tk.Label(
    right_panel,
    text="Prediction",
    font=("Arial", 18, "bold"),
    bg=styles.PANEL,
    fg=styles.TEXT
)

prediction_title.pack(pady=(20, 5))

prediction_label = tk.Label(
    right_panel,
    text="No Sign",
    font=("Arial", 24, "bold"),
    bg=styles.PANEL,
    fg=styles.GREEN
)

prediction_label.pack()

# =====================================================
# CONFIDENCE
# =====================================================

confidence_title = tk.Label(
    right_panel,
    text="Confidence",
    font=("Arial", 18, "bold"),
    bg=styles.PANEL,
    fg=styles.TEXT
)

confidence_title.pack(pady=(20, 5))

confidence_label = tk.Label(
    right_panel,
    text="0.00%",
    font=("Arial", 16),
    bg=styles.PANEL,
    fg=styles.CYAN
)

confidence_label.pack()

# =====================================================
# CONFIDENCE BAR
# =====================================================

confidence_bar = ttk.Progressbar(
    right_panel,
    orient="horizontal",
    mode="determinate",
    length=260
)

confidence_bar.pack(pady=10)

# =====================================================
# STATUS
# =====================================================

status_title = tk.Label(
    right_panel,
    text="Status",
    font=("Arial", 18, "bold"),
    bg=styles.PANEL,
    fg=styles.TEXT
)

status_title.pack(pady=(8, 3))

status_label = tk.Label(
    right_panel,
    text="🔴 No Hand Detected",
    font=("Arial", 15, "bold"),
    bg=styles.PANEL,
    fg="red"
)

status_label.pack()

# =====================================================
# STATISTICS
# =====================================================

stats_title = tk.Label(
    right_panel,
    text="Statistics",
    font=("Arial", 18, "bold"),
    bg=styles.PANEL,
    fg=styles.TEXT
)

stats_title.pack(pady=(8, 3))

prediction_count_label = tk.Label(
    right_panel,
    text="Total Predictions : 0",
    font=("Arial", 14),
    bg=styles.PANEL,
    fg=styles.YELLOW
)

prediction_count_label.pack()

# =====================================================
# CLOCK
# =====================================================

clock_label = tk.Label(
    right_panel,
    text="",
    font=("Arial", 13),
    bg=styles.PANEL,
    fg=styles.TEXT
)

clock_label.pack(pady=(5, 5))


def update_clock():

    current_time = datetime.now().strftime(
        "%d-%m-%Y   %I:%M:%S %p"
    )

    clock_label.config(
        text=current_time
    )

    root.after(
        1000,
        update_clock
    )


update_clock()

# =====================================================
# SENTENCE
# =====================================================

sentence_title = tk.Label(
    right_panel,
    text="Sentence",
    font=("Arial", 18, "bold"),
    bg=styles.PANEL,
    fg=styles.TEXT
)

sentence_title.pack(pady=(8, 3))

sentence_label = tk.Label(
    right_panel,
    text="",
    font=("Arial", 14),
    bg="#3A3A3A",
    fg=styles.YELLOW,
    wraplength=280,
    justify="left",
    anchor="nw",
    relief="sunken",
    bd=2,
    padx=10,
    pady=10,
    width=26,
    height=2
)

sentence_label.pack(padx=10, pady=(0, 8))

# =====================================================
# BUTTON FUNCTIONS
# =====================================================

def speak_sentence():

    global current_sign

    if current_sign != "" and current_sign != "No Sign":
        speak(current_sign)


def clear_sentence():

    global last_prediction
    global prediction_count
    global current_sign

    current_sign = ""

    sentence_label.config(text="")

    prediction_count = 0

    prediction_count_label.config(
        text="Total Predictions : 0"
    )

    last_prediction = ""

# =====================================================
# BUTTON FRAME
# =====================================================

button_frame = tk.Frame(
    right_panel,
    bg=styles.PANEL
)

button_frame.pack(fill="x", padx=15, pady=5)

# Speak Button
create_button(
    button_frame,
    "Speak Sentence",
    speak_sentence
).pack(fill="x", pady=5)

# Clear Button
create_button(
    button_frame,
    "Clear Sentence",
    clear_sentence
).pack(fill="x", pady=5)

# History Button
create_button(
    button_frame,
    "View History",
    open_history_window
).pack(fill="x", pady=5)

# =====================================================
# WEBCAM
# =====================================================

cap = cv2.VideoCapture(0)

# =====================================================
# UPDATE CAMERA
# =====================================================

def update_frame():

    global last_prediction
    global prediction_count

    ret, frame = cap.read()

    if ret:

        # Get prediction
        frame, prediction, confidence = recognize(frame)

        # -------------------------
        # Prediction
        # -------------------------

        prediction_label.config(text=prediction)

        # -------------------------
        # Confidence
        # -------------------------

        confidence_label.config(
            text=f"{confidence:.2f}%"
        )

        confidence_bar["value"] = confidence

        # -------------------------
        # Status
        # -------------------------

        if prediction != "No Sign":

            status_label.config(
                text="🟢 Hand Detected",
                fg="#00FF66"
            )

        else:

            status_label.config(
                text="🔴 No Hand Detected",
                fg="red"
            )
            
        # -------------------------
        # Sentence Builder
        # -------------------------
                # -------------------------
        # Current Sign
        # -------------------------

        global current_sign

        if prediction != "No Sign":

            if prediction != last_prediction:

                current_sign = prediction

                sentence_label.config(
                    text=current_sign
                )

                prediction_count += 1

                prediction_count_label.config(
                    text=f"Total Predictions : {prediction_count}"
                )

                last_prediction = prediction

        else:

            last_prediction = ""
       

        # -------------------------
        # Show Camera
        # -------------------------

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        img = Image.fromarray(rgb)

        img = img.resize((820, 620))

        imgtk = ImageTk.PhotoImage(img)

        camera_label.imgtk = imgtk

        camera_label.configure(image=imgtk)

    root.after(
        10,
        update_frame
    )

# =====================================================
# CLOSE APPLICATION
# =====================================================

def on_close():

    cap.release()

    cv2.destroyAllWindows()

    root.destroy()

# =====================================================
# START APPLICATION
# =====================================================

update_frame()

root.protocol(
    "WM_DELETE_WINDOW",
    on_close
)

root.mainloop()