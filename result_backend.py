import cv2
import os
import mysql.connector
from tkinter import messagebox

# Database connection
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",   # Replace with your DB password
            database="criminal_db"
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error connecting to DB: {err}")
        return None


# Function to capture face from webcam and save to criminal folder
def capture_criminal_face(filename="criminal.jpg", folder="criminal"):
    if not os.path.exists(folder):
        os.makedirs(folder)

    path = os.path.join(folder, filename)

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Camera Error", "Cannot access webcam")
        return None

    messagebox.showinfo("Camera", "Press 's' to capture the face, 'q' to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.imshow("Capture Criminal Face", frame)
        key = cv2.waitKey(1)

        # Press 's' to save the face
        if key & 0xFF == ord('s'):
            cv2.imwrite(path, frame)
            break
        # Press 'q' to quit without saving
        elif key & 0xFF == ord('q'):
            path = None
            break

    cap.release()
    cv2.destroyAllWindows()
    return path


# Function to detect criminal from database
def detect_criminal(image_path):
    """
    Compares the captured image with criminal DB entries.
    Currently matches by file name (can be extended to real face recognition)
    """
    conn = get_db_connection()
    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)

    # Extract image name without extension
    img_name = os.path.splitext(os.path.basename(image_path))[0]

    # Check DB for a match
    try:
        query = "SELECT * FROM criminals WHERE image_name = %s"
        cursor.execute(query, (img_name,))
        result = cursor.fetchone()
    except Exception as e:
        messagebox.showerror("DB Error", f"Error fetching data: {e}")
        result = None
    finally:
        cursor.close()
        conn.close()

    if result:
        return f"Detected: {result['name']} | Status: {result['status']}"
    else:
        return "No match found in database"
