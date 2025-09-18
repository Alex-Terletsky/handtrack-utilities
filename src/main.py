import cv2
import mediapipe as mp
import warnings
from gestures import classify_gesture
from macros import check_macro

warnings.filterwarnings("ignore", category=UserWarning)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,       # Use video stream (not static images)
    max_num_hands=2,              # Track up to 2 hands
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Open webcam and frame
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Failed to grab frame")
        break
    
    frame = cv2.flip(frame, 1)

    # Convert colors from BGR (OpenCV) to RGB (MediaPipe)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


    # Process frame for hand landmarks
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for idx, hand_landmarks in enumerate(result.multi_hand_landmarks):
            # Draw landmarks
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get handedness (Left/Right)
            hand_label = "Unknown"
            if result.multi_handedness and len(result.multi_handedness) > idx:
                hand_label = result.multi_handedness[idx].classification[0].label

            # Detect gesture from list of gestures
            gesture = classify_gesture(hand_landmarks, hand_label)

            # Check and trigger macros if a valid gesture is held
            check_macro(gesture)

            # Debug text overlay
            h, w, _ = frame.shape
            cx, cy = int(hand_landmarks.landmark[mp_hands.HandLandmark.WRIST].x * w), \
                     int(hand_landmarks.landmark[mp_hands.HandLandmark.WRIST].y * h)
            cv2.putText(frame, f"{hand_label}: {gesture}", (cx - 50, cy - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # Update display frame
    cv2.imshow("Hand Tracking", frame)

    # Exit program with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

