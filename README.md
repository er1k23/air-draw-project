# Air Draw Project

## Description

Air Draw is a real-time hand gesture recognition application that allows users to draw in the air using their fingers. The system detects hand landmarks using MediaPipe and interprets gestures to control drawing, erasing, color switching, and undo operations.

The processed video is streamed through a virtual camera using pyvirtualcam and OBS, making it usable in applications like Zoom, Telegram, and Google Meet.

---

## Features

* ✏️ Draw in the air using index finger
* 🧽 Erase drawings with a hand gesture
* ↩️ Undo the last stroke using a gesture
* 🎨 Change drawing color using gesture
* 🎨 Display current pen color
* 📷 Real-time webcam processing
* 🎥 Virtual camera output via OBS

---

## Technologies

* Python
* OpenCV
* MediaPipe
* NumPy
* pyvirtualcam
* OBS Virtual Camera

---

## Project Structure

```
air-draw-project/
│
├── app/
│   ├── main.py          # Main application loop
│   ├── gestures.py      # Gesture detection logic
│   ├── drawing.py       # Drawing and smoothing logic
│   ├── settings.py      # Configuration and constants
│   ├── state.py         # Runtime state management
│
├── models/
│   └── hand_landmarker.task
│
├── tests/
│   ├── test_drawing.py
│   └── test_gestures.py
│
├── run.py
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Activate virtual environment

```bash
source .venv/bin/activate
```

### 3. Start OBS Virtual Camera

* Open OBS
* Click **Start Virtual Camera**

### 4. Run the project

```bash
python run.py
```

### 5. Use in applications

In Zoom / Telegram / Google Meet, select:

```
OBS Virtual Camera
```

---

## Gestures

| Action       | Gesture Description                |
| ------------ | ---------------------------------- |
| Draw         | Index finger straight and highest  |
| Erase        | All fingers bent (fist)            |
| Undo         | Index + middle straight            |
| Change Color | All fingers straight (open palm ✋) |

---

## Tests

Run unit tests using:

```bash
pytest
```

Tests cover:

* Mathematical functions (distance, angle)
* Drawing utilities (smoothing, segment removal)

---

## How It Works

1. Webcam captures video frames
2. MediaPipe detects hand landmarks
3. Gesture logic interprets hand positions
4. Drawing logic renders strokes on the frame
5. Frame is streamed via pyvirtualcam to OBS Virtual Camera

