import os
import cv2
import numpy as np
import time
from tkinter import *
from tkinter import messagebox, filedialog, simpledialog
import mysql.connector
from PIL import Image, ImageTk

# ------------------ DATABASE SETUP ------------------
def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",        
            password="root",    
            database="criminal_db"
        )
    except:
        return None

# Modified this function to save only the detected face during upload
def add_criminal(name, image_path):
    img = cv2.imread(image_path)
    if img is None: return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    
    if len(faces) > 0:
        # If a face is found in the photo, crop and save only that face
        x, y, w, h = faces[0]
        face_only = img[y:y+h, x:x+w]
        _, buffer = cv2.imencode('.jpg', face_only)
        img_blob = buffer.tobytes()
    else:
        # If no face is found, save the full original photo
        with open(image_path, 'rb') as f:
            img_blob = f.read()

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO image (name, image) VALUES (%s, %s)", (name, img_blob))
        conn.commit()
        cursor.close()
        conn.close()

def get_criminals():
    criminals = []
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name, image FROM image")
        data = cursor.fetchall()
        for name, img_blob in data:
            nparr = np.frombuffer(img_blob, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            criminals.append({"name": name, "image": img})
        cursor.close()
        conn.close()
    return criminals

# ------------------ FACE DETECTION LOGIC ------------------
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def draw_geometric_mesh(frame, x, y, w, h):
    color = (255, 230, 0)
    length = 20
    cv2.line(frame, (x, y), (x + length, y), color, 2)
    cv2.line(frame, (x, y), (x, y + length), color, 2)
    cv2.line(frame, (x + w, y), (x + w - length, y), color, 2)
    cv2.line(frame, (x + w, y), (x + w, y + length), color, 2)

def open_camera_auto():
    cap = cv2.VideoCapture(0)
    start_time = None
    captured_path = "scan.jpg"
    found = False

    while True:
        ret, frame = cap.read()
        if not ret: break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) > 0:
            if start_time is None: start_time = time.time()
            elapsed = time.time() - start_time
            for (x, y, w, h) in faces:
                draw_geometric_mesh(frame, x, y, w, h)
                if elapsed < 2:
                    cv2.putText(frame, f"SCANNING... {int(2-elapsed)}s", (x, y-10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                else:
                    # Once scanning is complete, crop and save the face
                    face_crop = frame[y:y+h, x:x+w]
                    cv2.imwrite(captured_path, face_crop)
                    found = True
                    break
            if found: break
        else:
            start_time = None

        cv2.imshow("Criminal Scanner", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()
    return captured_path if found else None

def scan_face_opencv(captured_path):
    captured = cv2.imread(captured_path)
    if captured is None: return None
    
    captured_gray = cv2.cvtColor(captured, cv2.COLOR_BGR2GRAY)
    captured_gray = cv2.equalizeHist(captured_gray) # For lighting balance
    
    criminals = get_criminals()
    best_match = None
    max_score = 0.38 # Matching sensitivity threshold

    for c in criminals:
        try:
            criminal_gray = cv2.cvtColor(c['image'], cv2.COLOR_BGR2GRAY)
            criminal_gray = cv2.equalizeHist(criminal_gray)
            
            # Resize both images to the same dimensions for matching
            template = cv2.resize(criminal_gray, (100, 100))
            target = cv2.resize(captured_gray, (100, 100))
            
            res = cv2.matchTemplate(target, template, cv2.TM_CCOEFF_NORMED)
            _, max_val, _, _ = cv2.minMaxLoc(res)
            
            if max_val > max_score:
                max_score = max_val
                best_match = c
        except: continue
    return best_match

# ------------------ MAIN APP UI ------------------
class CriminalSystemApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Criminal Face Detection System")
        self.root.geometry("900x550")
        self.root.configure(bg="#081b33")
        self.show_home_page()

    def clear_root(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_home_page(self):
        self.clear_root()
        Label(self.root, text="WELCOME TO", font=("Arial", 14), fg="white", bg="#081b33").pack(pady=(80, 0))
        Label(self.root, text="CRIMINAL FACE DETECTION\nSYSTEM", font=("Arial", 32, "bold"),
              fg="#00e6ff", bg="#081b33", justify="center").pack(pady=20)
        Button(self.root, text="GET STARTED", font=("Arial", 12, "bold"), bg="#00bcd4", fg="white", 
               padx=20, pady=10, relief="flat", command=self.show_login_page).pack(pady=40)

    def show_login_page(self):
        self.clear_root()
        Label(self.root, text="CRIMINAL FACE\nDETECTION SYSTEM", font=("Arial", 24, "bold"),
              fg="#00e6ff", bg="#081b33", justify=LEFT).place(x=50, y=120)
        
        frame = Frame(self.root, bg="#102a44", width=280, height=320)
        frame.place(x=550, y=100)
        Label(frame, text="Login", font=("Arial", 18, "bold"), fg="white", bg="#102a44").place(x=100, y=20)
        
        self.email_ent = Entry(frame, width=25); self.email_ent.place(x=40, y=90)
        Label(frame, text="Email", fg="white", bg="#102a44").place(x=40, y=70)
        self.pass_ent = Entry(frame, width=25, show="*"); self.pass_ent.place(x=40, y=160)
        Label(frame, text="Password", fg="white", bg="#102a44").place(x=40, y=140)

        Button(frame, text="Login", width=15, bg="#00bcd4", fg="white", font=("Arial", 11, "bold"),
               command=self.show_dashboard).place(x=70, y=230)

    def show_dashboard(self):
        self.clear_root()
        nav = Frame(self.root, bg="#071a2f", height=50); nav.pack(fill=X)
        Label(nav, text="Criminal Face Detection System", fg="white", bg="#071a2f", font=("Arial", 11, "bold")).place(x=20, y=15)
        
        Label(self.root, text="Dashboard", font=("Arial", 26, "bold"), fg="#00e6ff", bg="#081b33").pack(pady=30)
        
        btn_frame = Frame(self.root, bg="#081b33"); btn_frame.pack(pady=20)
        
        up_f = Frame(btn_frame, bg="#102a44", width=180, height=140, cursor="hand2")
        up_f.grid(row=0, column=0, padx=40); up_f.pack_propagate(False)
        Label(up_f, text="⬆", font=("Arial", 30), fg="#00e6ff", bg="#102a44").pack(pady=15)
        Label(up_f, text="Upload Criminal", fg="white", bg="#102a44").pack()
        up_f.bind("<Button-1>", lambda e: self.handle_upload())

        sc_f = Frame(btn_frame, bg="#102a44", width=180, height=140, cursor="hand2")
        sc_f.grid(row=0, column=1, padx=40); sc_f.pack_propagate(False)
        Label(sc_f, text="🔍", font=("Arial", 30), fg="#00e6ff", bg="#102a44").pack(pady=15)
        Label(sc_f, text="Scan Face (Auto)", fg="white", bg="#102a44").pack()
        sc_f.bind("<Button-1>", lambda e: self.handle_scan())

    def handle_upload(self):
        path = filedialog.askopenfilename()
        if path:
            name = simpledialog.askstring("Input", "Criminal Name:")
            if name: 
                add_criminal(name, path)
                messagebox.showinfo("Success", "Criminal Added to DB")

    def handle_scan(self):
        scan_path = open_camera_auto()
        if scan_path:
            result = scan_face_opencv(scan_path)
            self.show_result_page(result, scan_path)

    def show_result_page(self, data, scan_path):
        self.clear_root()
        # Header (Found or Not)
        status = "MATCH FOUND - WANTED" if data else "NO MATCH FOUND"
        color = "#ff4d4d" if data else "#ffd700"
        Label(self.root, text=status, fg=color, bg="#081b33", font=("Arial", 24, "bold")).pack(pady=20)

        img_container = Frame(self.root, bg="#081b33")
        img_container.pack()

        # Left: Scan Image
        scan_img = Image.open(scan_path).resize((220, 260))
        scan_photo = ImageTk.PhotoImage(scan_img)
        f1 = Frame(img_container, bg="#081b33")
        f1.grid(row=0, column=0, padx=20)
        lbl1 = Label(f1, image=scan_photo); lbl1.image = scan_photo; lbl1.pack()
        Label(f1, text="Captured Scan", fg="white", bg="#081b33").pack()

        # Right:DB Image
        if data:
            db_img = cv2.cvtColor(data['image'], cv2.COLOR_BGR2RGB)
            db_img = Image.fromarray(cv2.resize(db_img, (220, 260)))
            db_photo = ImageTk.PhotoImage(db_img)
            f2 = Frame(img_container, bg="#081b33")
            f2.grid(row=0, column=1, padx=20)
            lbl2 = Label(f2, image=db_photo); lbl2.image = db_photo; lbl2.pack()
            Label(f2, text="Database Record", fg="white", bg="#081b33").pack()
            Label(self.root, text=f"NAME: {data['name']}", fg="white", bg="#081b33", font=("Arial", 20, "bold")).pack(pady=15)
        
        Button(self.root, text="BACK TO DASHBOARD", bg="#00bcd4", fg="white", font=("Arial", 10, "bold"), 
               command=self.show_dashboard, padx=20).pack(pady=10)

if __name__ == "__main__":
    root = Tk()
    app = CriminalSystemApp(root)
    root.mainloop()