# main.py
import cv2
import pyautogui
import time
import threading
from hand_tracker import HandTracker
from gesture_detector import GestureDetector
from mouse_controller import MouseController
import config
from utils import map_to_screen, exponential_moving_average

class HandMouseEngine:
    def __init__(self):
        self.running = False
        self.thread = None
        
    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        print("[Engine] Started.")

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)
        print("[Engine] Stopped.")

    def _run_loop(self):
        config.load_overrides()
        screen_w, screen_h = pyautogui.size()
        tracker = HandTracker()
        detector = GestureDetector()
        mouse = MouseController()
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("[Engine] Error: Could not open webcam.")
            self.running = False
            return

        prev_x, prev_y = pyautogui.position()
        
        while self.running:
            success, frame = cap.read()
            if not success:
                time.sleep(0.1)
                continue

            frame = cv2.flip(frame, 1)
            landmarks_raw = tracker.process(frame)
            
            if landmarks_raw:
                landmarks = [{"x": lm[0], "y": lm[1]} for lm in landmarks_raw]
                gestures = detector.detect(landmarks)
                
                # 1. Cursor Movement (Only in Palm Mode)
                if gestures["move_mode"]:
                    curr_x_norm, curr_y_norm = gestures["cursor_point"]
                    target_x, target_y = map_to_screen(
                        curr_x_norm, curr_y_norm, 
                        screen_w, screen_h, 
                        config.INTERACTION_AREA
                    )
                    
                    smooth_x = exponential_moving_average(prev_x, target_x, config.SMOOTHING_FACTOR)
                    smooth_y = exponential_moving_average(prev_y, target_y, config.SMOOTHING_FACTOR)
                    
                    mouse.move(int(smooth_x), int(smooth_y))
                    prev_x, prev_y = smooth_x, smooth_y
                
                # 2. Click (Palm -> Fist Transition)
                if gestures["left_click"]:
                    print("[Engine] Left Click triggered.")
                    mouse.left_click()
                
                # 3. Scroll (While in Fist)
                if gestures["scroll_delta"] != 0:
                    mouse.scroll(gestures["scroll_delta"])

            # Small delay to reduce CPU usage
            time.sleep(0.01)

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    # If run directly, just start and wait for Ctrl+C
    engine = HandMouseEngine()
    engine.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        engine.stop()
