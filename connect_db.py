import mysql.connector

# --- MySQL connection ---
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="criminal_db"
)

cursor = conn.cursor()

# --- Data to insert ---
name = "john"
image_file_path = r"C:\john.jpg"

# --- Read image in binary mode ---
with open(image_file_path, "rb") as f:
    binary_data = f.read()

# --- SQL insert (id is auto-generated) ---
sql = "INSERT INTO image (name, image_path) VALUES (%s, %s)"
cursor.execute(sql, (name, binary_data))

# --- Commit and close ---
conn.commit()
cursor.close()
conn.close()

print("Image inserted successfully!")
