import cv2
from tkinter import messagebox

def open_camera():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Camera Error", "Camera not accessible")
        return None

    captured_path = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Camera | Press S to Save | Q to Quit", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            captured_path = "captured.jpg"
            cv2.imwrite(captured_path, frame)
            messagebox.showinfo("Camera", "Image captured successfully")
            break
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return captured_path
