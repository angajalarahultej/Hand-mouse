# launcher.py
"""Launcher script to handle global hotkeys and toggle the Hand Mouse Engine.
Hotkey: Ctrl + R + E
"""
import time
from pynput import keyboard
from main import HandMouseEngine
import config

class HandMouseLauncher:
    def __init__(self):
        self.engine = HandMouseEngine()
        self.is_active = False
        
    def toggle(self):
        if self.is_active:
            print("\n[Launcher] Toggling OFF...")
            self.engine.stop()
            self.is_active = False
        else:
            print("\n[Launcher] Toggling ON...")
            self.engine.start()
            self.is_active = True

    def run(self):
        config.load_overrides()
        hotkey_str = config.TOGGLE_HOTKEY
        
        print(f"--- Hand Mouse Launcher ---")
        print(f"Global Hotkey: {hotkey_str}")
        print(f"Status: OFF")
        print(f"Press {hotkey_str} to toggle. Press Ctrl+C in this terminal to exit completely.")

        with keyboard.GlobalHotKeys({
            hotkey_str: self.toggle
        }) as h:
            try:
                h.join()
            except KeyboardInterrupt:
                if self.is_active:
                    self.engine.stop()
                print("\nLauncher terminated.")

if __name__ == "__main__":
    launcher = HandMouseLauncher()
    launcher.run()
