import cv2
from db import get_all_criminals

def detect_face(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None
    img = cv2.resize(img, (100, 100))
    return img

def scan_face(captured_path="captured.jpg"):
    captured_face = detect_face(captured_path)
    if captured_face is None:
        return None

    criminals = get_all_criminals()
    for _, name, img_path in criminals:
        criminal_face = detect_face(img_path)
        if criminal_face is None:
            continue

        # Simple comparison using Mean Squared Error
        mse = ((criminal_face.astype("float") - captured_face.astype("float")) ** 2).mean()
        if mse < 2000:  # Threshold
            return {"name": name, "status": "WANTED", "image": img_path}
    return None