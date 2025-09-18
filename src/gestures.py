from mediapipe.python.solutions.hands import HandLandmark as Landmark

# Gesture check order in main.py

def classify_gesture(landmarks, hand_label="Right"):
    if is_open_palm(landmarks):
        return "Open Palm"
    elif is_thumbs_up(landmarks, hand_label):
        return "Thumbs Up"
    elif is_fist(landmarks):
        return "Fist"
    elif is_one_finger(landmarks):
        return "One Finger"
    elif is_two_fingers(landmarks):
        return "Two Fingers"
    elif is_pinkie_up(landmarks):
        return "Pinkie Up"
    else:
        return "Unknown"


# Gesture Definition

def is_open_palm(landmarks):
    lm = landmarks.landmark
    return (
        lm[Landmark.INDEX_FINGER_TIP].y < lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y < lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y < lm[Landmark.RING_FINGER_PIP].y and
        lm[Landmark.PINKY_TIP].y < lm[Landmark.PINKY_PIP].y
    )

def is_thumbs_up(landmarks, hand_label):
    lm = landmarks.landmark
    thumb_up = lm[Landmark.THUMB_TIP].y < lm[Landmark.THUMB_IP].y
    fingers_curled = (
        lm[Landmark.INDEX_FINGER_TIP].y > lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y > lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y > lm[Landmark.RING_FINGER_PIP].y and
        lm[Landmark.PINKY_TIP].y > lm[Landmark.PINKY_PIP].y
    )

    if hand_label == "Right":
        # Thumb pointing left (x smaller) for right hand
        thumb_dir = lm[Landmark.THUMB_TIP].x < lm[Landmark.THUMB_IP].x
    else:  # Left hand
        # Thumb pointing right (x greater) for left hand
        thumb_dir = lm[Landmark.THUMB_TIP].x > lm[Landmark.THUMB_IP].x

    return thumb_up and fingers_curled and thumb_dir


def is_fist(landmarks): # Palm must face camera
    lm = landmarks.landmark
    return (
        lm[Landmark.INDEX_FINGER_TIP].y > lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y > lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y > lm[Landmark.RING_FINGER_PIP].y and
        lm[Landmark.PINKY_TIP].y > lm[Landmark.PINKY_PIP].y
    )

def is_one_finger(landmarks): # Index finger up
    lm = landmarks.landmark
    return (
        lm[Landmark.INDEX_FINGER_TIP].y < lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y > lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y > lm[Landmark.RING_FINGER_PIP].y and
        lm[Landmark.PINKY_TIP].y > lm[Landmark.PINKY_PIP].y
    )

def is_two_fingers(landmarks): # Peace sign
    lm = landmarks.landmark
    return (
        lm[Landmark.INDEX_FINGER_TIP].y < lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y < lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y > lm[Landmark.RING_FINGER_PIP].y and
        lm[Landmark.PINKY_TIP].y > lm[Landmark.PINKY_PIP].y
    )

def is_pinkie_up(landmarks):
    lm = landmarks.landmark
    return (
        lm[Landmark.PINKY_TIP].y < lm[Landmark.PINKY_PIP].y and
        lm[Landmark.INDEX_FINGER_TIP].y > lm[Landmark.INDEX_FINGER_PIP].y and
        lm[Landmark.MIDDLE_FINGER_TIP].y > lm[Landmark.MIDDLE_FINGER_PIP].y and
        lm[Landmark.RING_FINGER_TIP].y > lm[Landmark.RING_FINGER_PIP].y
    )

