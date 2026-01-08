import winsound
import threading
import time
import os

_alarm_active = False
_alarm_thread = None

ALARM_PATH = os.path.join("assets", "alarm.wav")

def _play_alarm_loop():
    global _alarm_active
    while _alarm_active:
        winsound.PlaySound(ALARM_PATH, winsound.SND_FILENAME)
        time.sleep(0.05)

def start_alarm():
    global _alarm_active, _alarm_thread

    if _alarm_active:
        return

    _alarm_active = True
    _alarm_thread = threading.Thread(
        target=_play_alarm_loop,
        daemon=True
    )
    _alarm_thread.start()

def stop_alarm():
    global _alarm_active
    _alarm_active = False
    winsound.PlaySound(None, winsound.SND_PURGE)
