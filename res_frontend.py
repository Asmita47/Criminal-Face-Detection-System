from tkinter import *

def result_page(status):
    root = Tk()
    root.title("Result")
    root.geometry("900x500")
    root.configure(bg="#071a2f")

    Label(root, text="Result",
          fg="#00eaff", bg="#071a2f",
          font=("Arial", 26, "bold")).pack(pady=20)

    Label(root, text=status,
          bg="red", fg="white",
          font=("Arial", 16, "bold"),
          width=12).pack(pady=10)

    Label(root, text="[ Criminal Face Image ]",
          fg="white", bg="#071a2f").pack(pady=20)

    Button(root, text="Back",
           bg="#00bcd4", fg="white",
           command=root.destroy).pack(pady=20)

    root.mainloop()