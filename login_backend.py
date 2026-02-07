from db import get_db
from dash_frontend import dashboard_page
from tkinter import messagebox

def check_login(email, password, root):
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                (email, password))
    if cur.fetchone():
        root.destroy()
        dashboard_page()
    else:
        messagebox.showerror("Error", "Invalid Login")