import time
from pynput.keyboard import Controller

keyboard = Controller()

# Macro Definitions
# Format: gesture_name: (key_to_press, hold_time_in_seconds)
MACROS = {
    "Two Fingers": ("m", 2),    # Mute hotkey
    "Pinkie Up": ("n", 2)       # Deafen hotkey
}

# Per gesture time held dictionary
_gesture_start_time = {}

def check_macro(gesture_name):
    current_time = time.time()

    if gesture_name not in MACROS:
        # Reset timer if gesture not active
        _gesture_start_time.pop(gesture_name, None)
        return

    key, hold_time = MACROS[gesture_name]

    # Start timer if first time seeing this gesture
    if gesture_name not in _gesture_start_time:
        _gesture_start_time[gesture_name] = current_time
        return

    # Check if hold time reached
    if current_time - _gesture_start_time[gesture_name] >= hold_time:
        keyboard.press(key)
        keyboard.release(key)
        # Reset the timer (is able to re-trigger while holding the gesture)
        _gesture_start_time[gesture_name] = current_time