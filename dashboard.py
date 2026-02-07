from tkinter import *
from tkinter import messagebox
import face_backend
from camera_backend import open_camera

root = Tk()
root.title("Criminal Face Detection System - Dashboard")
root.geometry("900x500")
root.configure(bg="#081b33")
root.resizable(False, False)

# ================= NAVBAR =================
navbar = Frame(root, bg="#071a2f", height=50)
navbar.pack(fill=X)
Label(navbar, text="Criminal Face Detection System", fg="white", bg="#071a2f",
      font=("Arial", 12, "bold")).place(x=20, y=15)
Label(navbar, text="Home", fg="white", bg="#071a2f", font=("Arial", 10)).place(x=780, y=15)
logout = Label(navbar, text="Logout", fg="white", bg="#071a2f",
               font=("Arial", 10), cursor="hand2")
logout.place(x=840, y=15)
logout.bind("<Button-1>", lambda e: root.destroy())

# ================= TITLE =================
Label(root, text="Dashboard", font=("Arial", 26, "bold"),
      fg="#00e6ff", bg="#081b33").pack(pady=30)
Label(root, text="Upload a face or scan to detect criminals", font=("Arial", 12),
      fg="white", bg="#081b33").pack(pady=5)

# ================= BUTTON FRAME =================
btn_frame = Frame(root, bg="#081b33")
btn_frame.pack(pady=40)

# UPLOAD FACE
upload = Frame(btn_frame, bg="#102a44", width=160, height=120, cursor="hand2")
upload.grid(row=0, column=0, padx=30)
upload.pack_propagate(False)
Label(upload, text="⬆", font=("Arial", 28), fg="#00e6ff", bg="#102a44").pack(pady=10)
Label(upload, text="Upload Face", font=("Arial", 11), fg="white", bg="#102a44").pack()

# SCAN FACE
scan = Frame(btn_frame, bg="#102a44", width=160, height=120, cursor="hand2")
scan.grid(row=0, column=1, padx=30)
scan.pack_propagate(False)
Label(scan, text="⬜", font=("Arial", 28), fg="#00e6ff", bg="#102a44").pack(pady=10)
Label(scan, text="Scan Face", font=("Arial", 11), fg="white", bg="#102a44").pack()

# ================= RESULTS =================
Label(root, text="Detection Results", font=("Arial", 14, "bold"),
      fg="#00e6ff", bg="#081b33").pack(pady=15)
result_label = Label(root, text="No results yet", font=("Arial", 11), fg="white", bg="#081b33")
result_label.pack()

# ================= FUNCTIONS =================
def update_results(name, status):
    result_label.config(text=f"Detected: {name} | Status: {status}")

def handle_upload(event=None):
    result = face_backend.upload_face()
    if result:
        update_results(result['name'], result['status'])
    else:
        update_results("No Match Found", "N/A")

def handle_scan(event=None):
    # Open camera and get captured image path
    captured_path = open_camera()
    if captured_path:
        # Send captured image to backend for recognition
        result = face_backend.scan_face(captured_path)
        if result:
            update_results(result['name'], result['status'])
        else:
            update_results("No Match Found", "N/A")
    else:
        update_results("Scan Cancelled", "N/A")

# ================= BIND EVENTS =================
upload.bind("<Button-1>", handle_upload)
scan.bind("<Button-1>", handle_scan)

root.mainloop()
