# Realtime Face Recognition with OpenCV

Python project for realtime face recognition from a webcam using `face_recognition`, OpenCV, and NumPy.

The current sample recognizes Ronaldo and Messi from the reference images `GOAT.jpg` and `messi.jpg`.

## Contributor

- [cta1511](https://github.com/cta1511)

## Requirements

- Python 3.9+
- Webcam access
- Native build tools required by `face_recognition`/`dlib`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python face_rec.py
```

Press `q` to quit the webcam window.

