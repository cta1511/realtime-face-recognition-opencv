# Realtime Face Recognition with OpenCV

This is a realtime face recognition project built with Python, OpenCV, and the `face_recognition` library. The program captures video from a webcam, detects faces in each frame, compares them with stored reference images, and displays the recognized person's name directly on the video window.

## Project Objectives

- Build a basic realtime face recognition application.
- Use a webcam as the image input source.
- Recognize faces based on existing reference images.
- Display a bounding box and the detected name on the video stream.
- Demonstrate how `face_recognition` can be combined with OpenCV for a computer vision task.

## Main Features

- Open the default webcam.
- Load known face images from local files.
- Extract face encodings from the reference images.
- Detect faces in realtime webcam frames.
- Compare detected faces with known face encodings.
- Label faces as `RONALDO`, `MESSI`, or `UNKNOWN`.
- Draw a rectangle and name label around each detected face.
- Press `q` to close the program.

## Technologies Used

- Python: main programming language.
- OpenCV (`opencv-python`): webcam access, image processing, and video display.
- face_recognition: face detection and face encoding.
- NumPy: numerical array handling and best-match selection.

## Project Structure

```text
.
|-- GOAT.jpg           # Reference image for Ronaldo
|-- messi.jpg          # Reference image for Messi
|-- face_rec.py        # Main face recognition program
|-- requirements.txt   # Required Python packages
|-- .gitignore         # Files and folders ignored by Git
`-- README.md          # Project documentation
```

## How It Works

1. The program opens the webcam using `cv2.VideoCapture(0)`.
2. The reference images `GOAT.jpg` and `messi.jpg` are loaded.
3. The `face_recognition` library extracts a face encoding from each reference image.
4. Each webcam frame is resized to 1/4 of its original size to improve processing speed.
5. The program detects face locations in the current frame.
6. For each detected face, the program creates a face encoding and compares it with the known encodings.
7. If a detected face matches a known face, the corresponding name is displayed.
8. If no match is found, the face is labeled as `UNKNOWN`.

## System Requirements

- Python 3.9 or later.
- A working webcam.
- macOS, Windows, or Linux.
- Native build tools required by `dlib`, which is used by `face_recognition`.

Note: `face_recognition` depends on `dlib`, so installation may require CMake or a compiler depending on your operating system.

## Installation

Clone the repository:

```bash
git clone https://github.com/cta1511/realtime-face-recognition-opencv.git
cd realtime-face-recognition-opencv
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on macOS/Linux:

```bash
source .venv/bin/activate
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Program

```bash
python face_rec.py
```

When the webcam window opens:

- Place a face in front of the camera.
- If the face matches a reference image, the name will appear below the bounding box.
- Press `q` to exit the program.

## Adding a New Face

1. Add a new face image to the project folder, for example `person.jpg`.
2. Load the new image in `face_rec.py`:

```python
person_image = face_recognition.load_image_file("person.jpg")
person_face_encoding = face_recognition.face_encodings(person_image)[0]
```

3. Add the new encoding to `known_face_encodings`:

```python
known_face_encodings = [
    ronaldo_face_encoding,
    si_face_encoding,
    person_face_encoding,
]
```

4. Add the corresponding name to `known_face_names`:

```python
known_face_names = [
    "RONALDO",
    "MESSI",
    "PERSON",
]
```

## Common Issues

### The Camera Cannot Be Opened

This may happen if another application is using the webcam or if the terminal/IDE does not have camera permission. Check your camera permissions and close other applications that may be using the webcam.

### `face_recognition` Installation Fails

This is usually caused by missing build dependencies for `dlib`. Install CMake and a compatible compiler for your operating system, then run:

```bash
pip install -r requirements.txt
```

### The Program Does Not Recognize a Face

- Make sure the reference image is clear and contains one main face.
- Use good lighting when testing with the webcam.
- Face the camera as directly as possible.
- Check that the image file names in the code match the actual file names.

## Limitations

- The current dataset is small and only includes Ronaldo and Messi.
- Recognition quality depends on camera quality and lighting conditions.
- There is no interface for managing known faces yet.
- Recognition history is not stored.
- The program is not optimized for many faces or high-resolution camera streams.

## Future Improvements

- Add new faces through a user interface or configuration file.
- Store known faces in a dedicated folder.
- Save recognition logs with timestamps.
- Build a simple graphical user interface.
- Optimize performance for multiple faces in the same frame.

## Contributor

- [cta1511](https://github.com/cta1511)
