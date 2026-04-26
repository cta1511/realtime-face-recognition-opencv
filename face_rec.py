import face_recognition
import cv2
import numpy as np

# Get a reference to webcam #0 (the default one)
video_capture = cv2.VideoCapture(0)

# Load a sample picture and learn how to recognize it.
ronaldo_image = face_recognition.load_image_file("GOAT.jpg")
ronaldo_face_encoding = face_recognition.face_encodings(ronaldo_image)[0] # 0 means taking the first face in the image

# Load a third sample picture and learn how to recognize it.
si_image = face_recognition.load_image_file("messi.jpg")
si_face_encoding = face_recognition.face_encodings(si_image)[0]


# Create arrays of known face encodings and their names
known_face_encodings = [
    ronaldo_face_encoding,
    si_face_encoding
]
known_face_names = [
    "RONALDO",
    "MESSI"
]

# Initialize some variables
face_locations = [] # store face coordinates, encodings, and names
face_encodings = []
face_names = []
process_this_frame = True

while True:
    # Grab a single frame of video
    ret, frame = video_capture.read()

    # If no frame is read, the webcam might not be accessible, so stop the program
    if not ret:
        print("Cannot open the camera. Exiting the program.")
        break

    

    # Only process every other frame of video to save time
    if process_this_frame:
        # Resize frame of video to 1/4 size for faster face recognition processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25) # resize to 1/4 for faster processing; (0, 0) keeps the scale from fx and fy

        # Convert the image from BGR color (which OpenCV uses) to RGB color (which face_recognition uses)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Find all the faces and face encodings in the current frame of video
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

        face_names = []
        for face_encoding in face_encodings:
            # Compare the face with known faces
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "UNKNOWN"  # Default to UNKNOWN if no match found

            # Use the known face with the smallest distance to the new face if no exact match
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index]:
                name = known_face_names[best_match_index]

            face_names.append(name)

    process_this_frame = not process_this_frame

    # Display the results
    for (top, right, bottom, left), name in zip(face_locations, face_names):
        # Scale back up face locations since the frame we detected in was scaled to 1/4 size
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        # Draw a box around the face
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)

        # Draw a label with a name below the face
        cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED) #draw a rectangle
        font = cv2.FONT_HERSHEY_DUPLEX                                                      #choose the font
        cv2.putText(frame, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 1)     #display name

    # Display the resulting image
    cv2.imshow('Video', frame)

    # Hit 'q' on the keyboard to quit!
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release handle to the webcam
video_capture.release()
cv2.destroyAllWindows()
