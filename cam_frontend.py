from tkinter import *
from cam_backend import detect_face

def camera_page():
    root = Tk()
    root.title("Camera Page")
    root.geometry("900x500")
    root.configure(bg="#071a2f")

    Label(root, text="Camera Page",
          fg="#00eaff", bg="#071a2f",
          font=("Arial", 26, "bold")).pack(pady=40)

    Label(root, text="Allow access to your camera to take a photo",
          fg="white", bg="#071a2f").pack()

    Button(root, text="Allow Camera",
           width=20, height=2,
           bg="#00bcd4", fg="white",
           command=lambda: detect_face(root)).pack(pady=30)

    root.mainloop()