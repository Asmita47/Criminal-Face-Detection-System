from tkinter import *
from home_backend import open_login

root = Tk()
root.title("Criminal Face Detection System")
root.geometry("900x500")
root.configure(bg="#071a2f")

Label(root, text="CRIMINAL FACE\nDETECTION SYSTEM",
      fg="#00eaff", bg="#071a2f",
      font=("Arial", 30, "bold")).place(x=180, y=120)

Label(root,
      text="An advanced system for identifying and tracking\ncriminal faces using facial recognition technology",
      fg="white", bg="#071a2f",
      font=("Arial", 12)).place(x=200, y=240)

Button(root, text="Login",
       width=15, bg="#00bcd4", fg="white",
       font=("Arial", 12),
       command=lambda: open_login(root)).place(x=350, y=320)

root.mainloop()