from tkinter import *
from tkinter import messagebox
from backend import register_user, login_user  # Import backend functions

root = Tk()
root.title("Criminal Face Detection System")
root.geometry("900x500")
root.configure(bg="#081b33")
root.resizable(False, False)

# NAVBAR
navbar = Frame(root, bg="#071a2f", height=50)
navbar.pack(fill=X)

Label(navbar, text="Criminal Face Detection System",
      fg="white", bg="#071a2f",
      font=("Arial", 12, "bold")).place(x=20, y=15)

Label(navbar, text="Home",
      fg="white", bg="#071a2f",
      font=("Arial", 10)).place(x=780, y=15)

Label(navbar, text="About",
      fg="white", bg="#071a2f",
      font=("Arial", 10)).place(x=840, y=15)

Label(navbar, text="Contact",
      fg="white", bg="#071a2f",
      font=("Arial", 10)).place(x=900, y=15)

# TITLE
title = Label(
    root,
    text="CRIMINAL FACE\nDETECTION SYSTEM",
    font=("Arial", 24, "bold"),
    fg="#00e6ff",
    bg="#081b33",
    justify=LEFT
)
title.place(x=50, y=120)

# DESCRIPTION
desc = Label(
    root,
    text="An advanced system for identifying and tracking\ncriminals using facial recognition technology.",
    font=("Arial", 12),
    fg="white",
    bg="#081b33",
    justify=LEFT
)
desc.place(x=50, y=200)

# LOGIN BOX
frame = Frame(root, bg="#102a44", width=260, height=300)
frame.place(x=580, y=100)

Label(frame, text="Login", font=("Arial", 16, "bold"),
      fg="white", bg="#102a44").place(x=90, y=20)

# Store entries in variables for access
email_entry = Entry(frame, width=25)
email_entry.place(x=25, y=80)
Label(frame, text="Email", fg="white", bg="#102a44").place(x=25, y=60)

password_entry = Entry(frame, width=25, show="*")
password_entry.place(x=25, y=140)
Label(frame, text="Password", fg="white", bg="#102a44").place(x=25, y=120)

# BUTTON FUNCTIONS
def login_action():
    email = email_entry.get()
    password = password_entry.get()
    result = login_user(email, password)
    messagebox.showinfo("Login", result)

def register_action():
    email = email_entry.get()
    password = password_entry.get()
    result = register_user(email, password)
    messagebox.showinfo("Register", result)

# BUTTONS
login_btn = Button(
    root, text="Login", width=12,
    bg="#00bcd4", fg="white",
    font=("Arial", 12, "bold"),
    relief=FLAT,
    command=login_action
)
login_btn.place(x=50, y=260)

register_btn = Button(
    root, text="Register", width=12,
    bg="#081b33", fg="#00bcd4",
    font=("Arial", 12, "bold"),
    highlightbackground="#00bcd4",
    highlightthickness=2,
    command=register_action
)
register_btn.place(x=190, y=260)

root.mainloop()
