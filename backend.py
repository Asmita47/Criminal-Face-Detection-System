import mysql.connector

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",        # usually localhost
    user="root",  # replace with your MySQL username
    password="root",  # replace with your MySQL password
    database="criminal_db"   # your database name
)

cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255)
)
""")
conn.commit()

def register_user(email, password):
    if not email or not password:
        return "All fields are required."
    try:
        cursor.execute("INSERT INTO users (email, password) VALUES (%s, %s)", (email, password))
        conn.commit()
        return "User registered successfully."
    except mysql.connector.IntegrityError:
        return "User already exists."

def login_user(email, password):
    cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
    user = cursor.fetchone()
    if user:
        return "Login successful."
    else:
        return "Invalid email or password."
