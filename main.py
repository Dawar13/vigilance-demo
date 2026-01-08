import cv2

from vision.face import detect_face
from vision.eyes import eyes_closed
from vision.headpose import head_away

from utils.timer import Timer
from alarm.sound import start_alarm, stop_alarm
from config.config import (
    EYE_CLOSED_THRESHOLD,
    HEAD_AWAY_THRESHOLD,
    FACE_MISSING_THRESHOLD,
    DT
)


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("ERROR: Cannot open webcam")
        return

    # Timers
    eye_timer = Timer()
    head_timer = Timer()
    face_timer = Timer()

    alarm_active = False

    print("Phase 4 Vigilance System Running")
    print("Press 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        face = detect_face(gray)

        # --- SIGNALS ---
        if face is not None:
            x, y, w, h = face
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            eyes_flag = eyes_closed(gray, face)
            head_flag = head_away(face, frame.shape[1])
            face_flag = False
        else:
            eyes_flag = False
            head_flag = False
            face_flag = True

        # --- TIMER UPDATES ---
        eye_timer.update(eyes_flag, DT)
        head_timer.update(head_flag, DT)
        face_timer.update(face_flag, DT)

        # --- VIOLATION CHECK ---
        eye_violation = eye_timer.exceeded(EYE_CLOSED_THRESHOLD)
        head_violation = head_timer.exceeded(HEAD_AWAY_THRESHOLD)
        face_violation = face_timer.exceeded(FACE_MISSING_THRESHOLD)

        violation = eye_violation or head_violation or face_violation

        # --- ALARM CONTROL ---
        if violation and not alarm_active:
            start_alarm()
            alarm_active = True

        if not violation and alarm_active:
            stop_alarm()
            alarm_active = False

        # --- UI COLORS ---
        GREEN = (0, 255, 0)
        RED = (0, 0, 255)

        eye_color = RED if eye_violation else GREEN
        head_color = RED if head_violation else GREEN
        face_color = RED if face_violation else GREEN

        # --- OVERLAY ---
        cv2.putText(frame, f"Eyes closed: {eye_violation}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, eye_color, 2)

        cv2.putText(frame, f"Head away: {head_violation}",
                    (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, head_color, 2)

        cv2.putText(frame, f"Face missing: {face_violation}",
                    (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, face_color, 2)

        cv2.putText(frame, f"ALARM: {alarm_active}",
                    (20, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                    RED if alarm_active else GREEN, 2)

        cv2.imshow("Phase 4 – Vigilance System", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    stop_alarm()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
