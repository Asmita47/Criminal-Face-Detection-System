from tkinter import *
from camera_backend import open_camera   # backend import

root = Tk()
root.title("Criminal Face Detection System - Camera")
root.geometry("900x500")
root.configure(bg="#081b33")
root.resizable(False, False)

# ================= NAVBAR =================
navbar = Frame(root, bg="#071a2f", height=50)
navbar.pack(fill=X)

Label(
    navbar,
    text="Criminal Face Detection System",
    fg="#00e6ff",
    bg="#071a2f",
    font=("Arial", 12, "bold")
).place(x=20, y=12)

Button(
    navbar, text="Home",
    bg="#071a2f", fg="white",
    font=("Arial", 10),
    relief=FLAT
).place(x=780, y=10)

Button(
    navbar, text="Logout",
    bg="#071a2f", fg="white",
    font=("Arial", 10),
    relief=FLAT
).place(x=830, y=10)

# ================= CAMERA PAGE =================
Label(
    root,
    text="Camera Page",
    font=("Arial", 24, "bold"),
    fg="#00e6ff",
    bg="#081b33"
).place(x=350, y=120)

Label(
    root,
    text="Allow access to your camera to take a photo",
    font=("Arial", 12),
    fg="white",
    bg="#081b33"
).place(x=300, y=170)

# ================= CAMERA ICON =================
canvas = Canvas(root, width=120, height=90, bg="#081b33", highlightthickness=0)
canvas.place(x=390, y=210)

canvas.create_rectangle(20, 30, 100, 80, outline="#00e6ff", width=3)
canvas.create_rectangle(40, 15, 80, 30, outline="#00e6ff", width=3)
canvas.create_oval(45, 40, 75, 70, outline="#00e6ff", width=3)

# ================= ALLOW CAMERA BUTTON =================
Button(
    root,
    text="Allow Camera",
    width=18,
    bg="#00bcd4",
    fg="white",
    font=("Arial", 12, "bold"),
    relief=FLAT,
    command=open_camera   # backend connected
).place(x=360, y=330)

root.mainloop()