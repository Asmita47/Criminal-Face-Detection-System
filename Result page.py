import cv2
from tkinter import *
from tkinter import messagebox
import os
import result_backend
def cv2_to_tk_photo(img_path):
    """
    Convert OpenCV image to Tkinter PhotoImage without PIL
    """
    if not os.path.exists(img_path):
        messagebox.showerror("Error", f"Image not found: {"E:\OneDrive\Desktop\criminal\criminal.jpg"}")
        return None

    img = cv2.imread(img_path)
    if img is None:
        messagebox.showerror("Error", f"Failed to read image: {"E:\OneDrive\Desktop\criminal\criminal.jpg"}")
        return None

    # Resize to fit the UI
    img = cv2.resize(img, (150, 180))

    # Convert BGR -> RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Encode as PNG in memory
    ret, buf = cv2.imencode(".png", img)
    if not ret:
        messagebox.showerror("Error", "Failed to encode image")
        return None

    # Convert to Tkinter PhotoImage
    return PhotoImage(data=buf.tobytes())

# ---------------- Tkinter Window ----------------
root = Tk()
root.title("Criminal Face Detection System")
root.geometry("900x500")
root.configure(bg="#0b2a4a")
root.resizable(False, False)

# Top bar
top = Frame(root, bg="#081f3a", height=50)
top.pack(fill=X)

Label(top, text="Criminal Face Detection System",
      fg="white", bg="#081f3a",
      font=("Arial", 14, "bold")).place(x=20, y=10)

Label(top, text="Home    Logout",
      fg="white", bg="#081f3a",
      font=("Arial", 12)).place(x=780, y=12)

# Result heading
Label(root, text="Result",
      fg="#6fe3ff", bg="#0b2a4a",
      font=("Arial", 28, "bold")).pack(pady=30)

# Criminal label
Label(root, text="Criminal",
      fg="white", bg="#d9534f",
      font=("Arial", 14, "bold"),
      width=12, height=1).pack(pady=10)

# Load image from "criminal/criminal.jpg"
image_path = os.path.join("criminal", "criminal.jpg")  # <-- folder "criminal", image "criminal.jpg"
photo = cv2_to_tk_photo(image_path)

if photo:
    img_label = Label(root, image=photo, bg="#0b2a4a", bd=3, relief="solid")
    img_label.image = photo  # Keep reference
    img_label.pack(pady=15)

# Back button
Button(root, text="Back",
       font=("Arial", 12, "bold"),
       bg="#2ea3ff", fg="white",
       width=10, relief=FLAT).pack(pady=20)

root.mainloop()
