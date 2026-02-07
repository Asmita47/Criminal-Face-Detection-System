from tkinter import *
from login_backend import check_login

def login_page():
    root = Tk()
    root.title("Login")
    root.geometry("400x350")
    root.configure(bg="#071a2f")

    frame = Frame(root, bg="#0b2c4d")
    frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=300, height=260)

    Label(frame, text="Login",
          bg="#0b2c4d", fg="#00eaff",
          font=("Arial", 20, "bold")).pack(pady=20)

    email = Entry(frame, width=25)
    email.pack(pady=10)

    password = Entry(frame, width=25, show="*")
    password.pack(pady=10)

    Button(frame, text="Login",
           bg="#00bcd4", fg="white",
           command=lambda: check_login(email.get(), password.get(), root)
           ).pack(pady=20)

    root.mainloop()