import mediapipe as mp

print("MediaPipe version:", mp.__version__)
print("Has solutions:", hasattr(mp, "solutions"))

# This is the critical line
print("FaceMesh class:", mp.solutions.face_mesh.FaceMesh)
