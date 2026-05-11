"""mouse_controller.py
Wrapper for mouse actions using PyAutoGUI.
"""
import time
import pyautogui

# Disable failsafe to prevent accidental crashes during hand control
pyautogui.FAILSAFE = False

class MouseController:
    def __init__(self, click_cooldown: float = 0.5):
        self.last_click_time = 0.0
        self.click_cooldown = click_cooldown

    def move(self, x: int, y: int):
        pyautogui.moveTo(x, y)

    def left_click(self):
        """Perform a single left click with debounce."""
        now = time.time()
        if now - self.last_click_time > self.click_cooldown:
            pyautogui.click(button='left')
            self.last_click_time = now

    def scroll(self, amount: int):
        """Scroll the mouse wheel."""
        pyautogui.scroll(amount)
