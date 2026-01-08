import time
import numpy as np

def calibrate(cap, landmark_detector, ear_fn, headpose_fn):
    print("Calibration started.")
    print("Sit normally, look forward, eyes open.")

    ears = []
    yaws = []
    pitches = []

    start = time.time()
    while time.time() - start < 3.0:
        ret, frame = cap.read()
        if not ret:
            continue

        h, w, _ = frame.shape
        landmarks = landmark_detector.detect(frame)
        if landmarks is None:
            continue

        ear = ear_fn(landmarks, w, h)
        yaw, pitch = headpose_fn(landmarks)

        ears.append(ear)
        yaws.append(yaw)
        pitches.append(pitch)

    baseline = {
        "ear_open": float(np.mean(ears)),
        "yaw_min": float(np.percentile(yaws, 10)),
        "yaw_max": float(np.percentile(yaws, 90)),
        "pitch_min": float(np.percentile(pitches, 10)),
        "pitch_max": float(np.percentile(pitches, 90)),
    }

    print("Calibration complete.")
    print(baseline)

    return baseline
