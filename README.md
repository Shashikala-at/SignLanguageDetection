# Sign Language Detection & Translation System

## Project Overview

The **Sign Language Detection & Translation System** is a real-time computer vision and machine learning application designed to reduce communication barriers between sign language users and people who do not understand sign language.

The system uses a webcam to capture hand gestures, detects hand landmarks using MediaPipe, and classifies recognized gestures using a trained machine learning model. The recognized signs are displayed as text and can also be converted into speech.

The application provides an interactive desktop dashboard for real-time gesture recognition and prediction monitoring.

## Key Features

- **Real-Time Sign Detection:** Recognizes hand gestures through a webcam.
- **Hand Landmark Detection:** Uses MediaPipe to detect and track hand landmarks.
- **Machine Learning Classification:** Predicts signs using a trained classification model.
- **Live Confidence Score:** Displays prediction confidence with a progress bar.
- **Current Sign Display:** Shows the latest recognized sign.
- **Text-to-Speech:** Converts recognized signs into spoken output.
- **Prediction Statistics:** Displays the total number of recognized signs.
- **Prediction History:** Provides a history window for viewing stored predictions.
- **Interactive Dashboard:** User-friendly interface developed using Tkinter.
- **Clear Functionality:** Allows users to clear the currently displayed sign.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| Scikit-learn | Machine learning classification |
| NumPy | Numerical operations |
| Tkinter | Graphical user interface |
| Pillow | Image processing and display |
| CSV | Prediction history storage |
| Text-to-Speech | Speech output |

## Project Structure

```text
SignLanguageDetection/
│
├── dataset/
│
├── models/
│   └── sign_model.pkl
│
├── gui/
│   ├── dashboard.py
│   ├── history_window.py
│   ├── styles.py
│   └── widgets.py
│
├── utils/
│   ├── recognizer.py
│   ├── sentence_builder.py
│   ├── speech.py
│   └── dataset_creator.py
│
├── logs/
│   └── history.csv
│
├── collect_data.py
├── train.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shashikala-at/SignLanguageDetection.git
```

### 2. Navigate to the Project Directory

```bash
cd SignLanguageDetection
```

### 3. Create a Virtual Environment

```bash
python -m venv venv310
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv310\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

Make sure your webcam is connected and the trained model is available inside the `models` folder.

## Running the Application

Start the application using:

```bash
python -m gui.dashboard
```

The application will open the desktop dashboard and activate the webcam for real-time sign recognition.

## How It Works

1. The webcam captures live video frames.
2. OpenCV processes the captured frames.
3. MediaPipe detects hand landmarks.
4. The extracted landmark coordinates are passed to the trained machine learning model.
5. The model predicts the corresponding sign.
6. The detected sign and confidence score are displayed on the dashboard.
7. The recognized sign can be converted into speech using the Speak button.

## Dashboard Functionalities

| Component | Description |
|---|---|
| Live Camera | Displays real-time webcam feed |
| Prediction | Shows the recognized sign |
| Confidence | Displays prediction confidence |
| Status | Indicates hand detection status |
| Statistics | Displays total prediction count |
| Clock | Displays current date and time |
| Detected Sign | Displays the latest recognized sign |
| Speak Sentence | Speaks the currently displayed sign |
| Clear Sentence | Clears the displayed sign |
| View History | Opens the prediction history window |

## Dataset Enhancement

The system supports further development by collecting additional samples for existing signs and introducing new sign classes.

The dataset can be expanded to improve recognition performance and support a wider vocabulary.

After collecting new samples, the dataset must be processed and the machine learning model retrained.

## Future Enhancements

- Expand the dataset with additional sign language gestures.
- Improve recognition accuracy and confidence.
- Support more complex and dynamic gestures.
- Introduce multilingual speech output.
- Enhance gesture recognition under different lighting conditions.
- Extend the system to support more sign vocabulary.

## Applications

- Accessibility and inclusive communication.
- Educational institutions.
- Healthcare communication assistance.
- Public service environments.
- Human-computer interaction.

## Author

**Shashikala A T**

GitHub: https://github.com/Shashikala-at

## Repository

[Sign Language Detection & Translation System – GitHub](https://github.com/Shashikala-at/SignLanguageDetection)

---

**Note:** This project is an ongoing implementation. Recognition capabilities depend on the signs included in the training dataset and the trained model.
