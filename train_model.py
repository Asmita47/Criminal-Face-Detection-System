import cv2
import os
import numpy as np

dataset_path = "dataset"
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []
label_map = {}
current_id = 0

for person_name in os.listdir(dataset_path):
    person_path = os.path.join(dataset_path, person_name)
    if not os.path.isdir(person_path):
        continue
    label_map[current_id] = person_name
    for image_name in os.listdir(person_path):
        img_path = os.path.join(person_path, image_name)
        gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if gray is None:
            continue
        faces.append(gray)
        labels.append(current_id)
    current_id += 1

if len(faces) == 0:
    print("No images found in dataset!")
    exit()

recognizer.train(faces, np.array(labels))
recognizer.save("lbph_model.yml")
np.save("label_map.npy", label_map)

print("Training complete!")
