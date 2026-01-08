import cv2

face_cascade = cv2.CascadeClassifier(
    "assets/haarcascade_frontalface_default.xml"
)

def detect_face(gray):
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )
    if len(faces) == 0:
        return None
    return faces[0]  # (x, y, w, h)
