def head_away(face_box, frame_width):
    x, _, w, _ = face_box
    face_center = x + w / 2
    frame_center = frame_width / 2

    return abs(face_center - frame_center) > frame_width * 0.15
