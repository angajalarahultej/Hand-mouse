# gesture_detector.py
"""Detect gestures from MediaPipe hand landmarks.
Implements:
1. Open Palm -> Move cursor.
2. Fist transition -> Left Click.
3. Fist + Vertical movement -> Scroll.
"""
from typing import List, Tuple, Dict, Optional
import config

class GestureDetector:
    def __init__(self):
        self.prev_state = "UNKNOWN"  # "PALM", "FIST", or "UNKNOWN"
        self.fist_start_y = None
        self.scroll_threshold = 0.05  # normalized distance to trigger scroll
        
    def get_finger_states(self, landmarks: List[Dict]) -> List[bool]:
        """Returns a list of bools indicating if each finger is up.
        Order: Index, Middle, Ring, Pinky, Thumb.
        """
        states = []
        # Index (8,6), Middle (12,10), Ring (16,14), Pinky (20,18)
        for tip, pip in [(8, 6), (12, 10), (16, 14), (20, 18)]:
            states.append(landmarks[tip]['y'] < landmarks[pip]['y'])
        
        # Thumb (4,2) - vertical check for simplicity
        states.append(landmarks[4]['y'] < landmarks[2]['y'])
        return states

    def detect(self, landmarks: List[Dict]) -> Dict:
        """Interpret hand landmarks into mouse commands."""
        fingers_up = self.get_finger_states(landmarks)
        num_up = sum(fingers_up)
        
        current_state = "UNKNOWN"
        if num_up >= 4:  # Open Palm (4 or 5 fingers)
            current_state = "PALM"
        elif num_up <= 1:  # Fist (0 or 1 finger up)
            current_state = "FIST"
            
        left_click = False
        scroll_delta = 0
        
        # Transition Logic
        if self.prev_state == "PALM" and current_state == "FIST":
            # Transition from Open Palm to Fist triggers a single click
            left_click = True
            # Store initial Y to start scrolling from this point
            self.fist_start_y = landmarks[0]['y'] # Use wrist (0) or index base for scroll reference
        
        # Scrolling logic while in FIST state
        if current_state == "FIST" and self.fist_start_y is not None:
            current_y = landmarks[0]['y']
            diff = self.fist_start_y - current_y # Up is negative in MP y, so palm-up = diff positive
            
            # If moved enough, scroll and reset start point for continuous scrolling
            if abs(diff) > self.scroll_threshold:
                scroll_delta = config.SCROLL_SPEED if diff > 0 else -config.SCROLL_SPEED
                self.fist_start_y = current_y
        else:
            if current_state == "PALM":
                self.fist_start_y = None

        self.prev_state = current_state
        
        idx_tip = landmarks[8] # Still use index tip for cursor mapping
        return {
            "cursor_point": (idx_tip['x'], idx_tip['y']),
            "move_mode": (current_state == "PALM"),
            "left_click": left_click,
            "scroll_delta": scroll_delta,
        }
