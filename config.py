# config.py
"""Configuration constants and helper to load JSON overrides.
All values are expressed in normalized coordinates (0‑1) unless otherwise noted.
"""
import json
import os
from typing import Any, Dict

# Screen dimensions will be set at runtime (pyautogui.size())
SCREEN_WIDTH: int = 0
SCREEN_HEIGHT: int = 0

# Hotkey to toggle the system (Ctrl + R + E)
# In pynput format: <ctrl>+r+e
TOGGLE_HOTKEY: str = "<ctrl>+r+e"

# Smoothing (EMA) factor – lower value = more smoothing/less jitter
SMOOTHING_FACTOR: float = 0.12

# Scroll settings
SCROLL_SPEED: int = 15
SCROLL_THRESHOLD: float = 0.05

# Interaction area
INTERACTION_AREA: Dict[str, float] = {
    "x_min": 0.15,
    "x_max": 0.85,
    "y_min": 0.15,
    "y_max": 0.85,
}

def load_overrides(path: str = "config_override.json") -> None:
    """Load a JSON file and update globals."""
    if not os.path.isfile(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            data: Dict[str, Any] = json.load(f)
        globals().update(data)
    except Exception as e:
        print(f"[config] Failed to load overrides from {path}: {e}")
