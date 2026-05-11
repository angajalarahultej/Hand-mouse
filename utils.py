# utils.py
"""Utility helper functions for the touchless virtual mouse project.
Provides geometry calculations, smoothing, and screen mapping.
"""
import math
from typing import Tuple

def euclidean(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
    """Return Euclidean distance between two (x, y) points."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def angle_between(v1: Tuple[float, float], v2: Tuple[float, float]) -> float:
    """Return the angle in degrees between two vectors.
    Vectors are given as (dx, dy).
    """
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    mag1 = math.hypot(*v1)
    mag2 = math.hypot(*v2)
    if mag1 == 0 or mag2 == 0:
        return 0.0
    cos_angle = max(min(dot / (mag1 * mag2), 1.0), -1.0)
    return math.degrees(math.acos(cos_angle))

def exponential_moving_average(prev: float, new: float, alpha: float) -> float:
    """Simple EMA smoothing.
    alpha in [0,1] where higher means less smoothing.
    """
    return alpha * new + (1 - alpha) * prev

def map_to_screen(x_norm: float, y_norm: float, screen_w: int, screen_h: int,
                  area: dict) -> Tuple[int, int]:
    """Map normalized webcam coordinates to absolute screen coordinates.
    The *area* dict defines a sub‑region of the webcam frame that controls the cursor,
    with keys x_min, x_max, y_min, y_max expressed as fractions of the frame size.
    """
    # Clamp to interaction area
    x_clamped = max(area["x_min"], min(area["x_max"], x_norm))
    y_clamped = max(area["y_min"], min(area["y_max"], y_norm))
    # Scale to screen
    x_screen = int((x_clamped - area["x_min"]) / (area["x_max"] - area["x_min"]) * screen_w)
    y_screen = int((y_clamped - area["y_min"]) / (area["y_max"] - area["y_min"]) * screen_h)
    return x_screen, y_screen
