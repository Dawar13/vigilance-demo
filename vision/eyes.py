import cv2
import numpy as np

eye_cascade = cv2.CascadeClassifier(
    "assets/haarcascade_eye.xml"
)

def eyes_closed(gray, face_box):
    x, y, w, h = face_box
    roi = gray[y:y+h//2, x:x+w]  # upper half of face

    eyes = eye_cascade.detectMultiScale(roi)

    return len(eyes) == 0
