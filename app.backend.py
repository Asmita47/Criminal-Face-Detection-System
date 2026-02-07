import sqlite3

DB_NAME = "criminal_db.sqlite"

def login_user(email, password):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            return "success"
        else:
            return "Invalid email or password."
    except Exception as e:
        return f"Database Error: {e}"

def register_user(email, password):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))
        conn.commit()
        conn.close()
        return "Registration successful!"
    except sqlite3.IntegrityError:
        return "Email already registered."
    except Exception as e:
        return f"Error: {e}"