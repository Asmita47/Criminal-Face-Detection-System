import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",            # your MySQL username
            password="root", # your MySQL password
            database="criminal_db"
        )
        return conn
    except Error as e:
        print(f"Database Connection Error: {e}")
        return None

# Add a new criminal
def add_criminal(name, image_path):
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO image (name, image_path) VALUES (%s, %s)", (name, image_path))
        conn.commit()
        cursor.close()
        conn.close()

# Get all criminals
def get_all_criminals():
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM image")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return data
    return []
