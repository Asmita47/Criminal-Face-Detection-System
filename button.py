import win32gui
import win32con

# Find the window by its title
hwnd = win32gui.FindWindow(None, "Untitled - Notepad")  # Replace with your window title

if hwnd:
    # Minimize
    win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)

    # Maximize
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)

    # Restore (normal size)
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
else:
    print("Window not found!")