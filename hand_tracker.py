# hand_tracker.py
"""Hand tracking wrapper around MediaPipe.
Provides a simple interface:
    tracker = HandTracker()
    landmarks = tracker.process(frame)  # returns list of 21 (x, y) normalized points or None
"""
import cv2
import mediapipe as mp
from typing import List, Optional, Tuple

# MediaPipe hand solution constants
mp_hands = mp.solutions.hands

class HandTracker:
    def __init__(self, max_num_hands: int = 1, detection_confidence: float = 0.7, tracking_confidence: float = 0.7):
        self.hands = mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )
        self.mp_draw = mp.solutions.drawing_utils

    def process(self, frame) -> Optional[List[Tuple[float, float]]]:
        """Detect hand landmarks.
        Returns a list of (x, y) normalized coordinates for the first hand detected,
        or ``None`` if no hand is present.
        """
        # Convert BGR to RGB as MediaPipe expects RGB images
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        self.current_results = results.multi_hand_landmarks
        
        if not results.multi_hand_landmarks:
            return None
        # Use only the first detected hand
        hand_landmarks = results.multi_hand_landmarks[0]
        landmarks: List[Tuple[float, float]] = []
        for lm in hand_landmarks.landmark:
            landmarks.append((lm.x, lm.y))
        return landmarks

    def draw(self, frame):
        """Draw hand landmarks on the provided frame for visual feedback."""
        if not hasattr(self, 'current_results') or not self.current_results:
            return frame
        
        for hand_landmarks in self.current_results:
            self.mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
        return frame
