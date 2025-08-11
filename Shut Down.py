import pygetwindow as gw
import pyautogui
import win32gui
import time

# Get the title of the current console so we can skip it
console_hwnd = win32gui.GetForegroundWindow()
console_title = win32gui.GetWindowText(console_hwnd)

# Get all window titles
windows = gw.getAllTitles()

for title in windows:
    if title.strip() and console_title not in title:  # Skip empty & our own console
        try:
            win = gw.getWindowsWithTitle(title)[0]
            if win.isActive:  # If already active, just send Alt+F4
                pyautogui.hotkey('alt', 'f4')
            else:
                win.activate()  # Bring to front
                time.sleep(0.3)
                pyautogui.hotkey('alt', 'f4')
            time.sleep(0.3)  # Pause between closes
        except Exception as e:
            print(f"Could not close {title}: {e}")
