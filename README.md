# Touchless Virtual Mouse (Hotkey Toggled)

A system-wide gesture control tool that allows you to control your mouse without touching your device.

## New Features
- **Global Toggle**: Use `Ctrl + R + E` to start or stop gesture control from anywhere.
- **Fist Click**: Make a fist (transition from open palm) to perform a single left click.
- **Fist Scroll**: Keep your fist closed and move your hand UP or DOWN to scroll.
- **Background Mode**: Runs silently with no preview window.
- **Stable Tracking**: High-precision jitter reduction and automatic hand recovery.

## Gesture Guide
1. **Move Cursor**: Show an **Open Palm** (all fingers extended).
2. **Left Click**: Transition from **Open Palm → Fist**. (Triggers exactly once).
3. **Scroll**: While keeping your **Fist** closed, move your hand vertically.
4. **Return to Move**: Reopen your palm to stop scrolling and resume cursor movement.

## Installation
Ensure you have the required packages:
```bash
pip install opencv-python mediapipe pyautogui numpy scipy pynput
```

## How to Run
1. Start the launcher in your terminal:
   ```bash
   python3 launcher.py
   ```
2. Press **`Ctrl + R + E`** to toggle the gesture control ON.
3. Use the gestures listed above.
4. Press **`Ctrl + R + E`** again to toggle OFF and release the camera.

## Configuration (`config.py`)
- `TOGGLE_HOTKEY`: Change the activation shortcut (default is `<ctrl>+r+e`).
- `SMOOTHING_FACTOR`: Adjust cursor stability.
- `SCROLL_SPEED`: Sensitivity of the scrolling gesture.
