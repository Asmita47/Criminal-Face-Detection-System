from tkinter import *
from dash_backend import open_camera

def dashboard_page():
    root = Tk()
    root.title("Dashboard")
    root.geometry("900x500")
    root.configure(bg="#071a2f")

    Label(root, text="Dashboard",
          fg="#00eaff", bg="#071a2f",
          font=("Arial", 26, "bold")).pack(pady=30)

    Label(root, text="Upload a face or scan to detect criminals",
          fg="white", bg="#071a2f").pack()

    Button(root, text="Upload Face",
           width=18, height=2,
           bg="#0b2c4d", fg="white").place(x=280, y=200)

    Button(root, text="Scan Face",
           width=18, height=2,
           bg="#0b2c4d", fg="white",
           command=lambda: open_camera(root)).place(x=480, y=200)

    Label(root, text="Detection Results\nNo results yet",
          fg="white", bg="#071a2f").place(x=380, y=300)

    root.mainloop()