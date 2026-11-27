"""
A-Z photos se hath ke 21 points nikalta hai aur ek JSON file banata hai.

Input : data/asl_alphabet_train/A, B, ... Z  (aap ki downloaded photos)
Output: models/az_dataset.json
"""
import json
import os
import random

import cv2
import mediapipe as mp
import numpy as np

DATA_DIR = "data/asl_alphabet_train"
OUT_FILE = "models/az_dataset.json"
PER_CLASS = 150   # har letter se itni photos lega (speed ke liye)
SEED = 42


def normalize(landmarks):
    """Hath ko wrist par center karta hai aur size ko 1 ke barabar karta hai."""
    pts = np.array([[p.x, p.y, p.z] for p in landmarks])
    pts = pts - pts[0]
    scale = np.max(np.linalg.norm(pts, axis=1)) or 1.0
    return (pts / scale).flatten().round(4).tolist()


def main():
    if not os.path.isdir(DATA_DIR):
        raise SystemExit(f"Folder nahi mila: {DATA_DIR}. Dataset ko is jagah copy karein.")

    # Sirf A se Z tak ke folders. "del", "nothing", "space" chhod dete hain.
    labels = sorted(d for d in os.listdir(DATA_DIR) if len(d) == 1 and d.isalpha())
    if not labels:
        raise SystemExit(f"{DATA_DIR} mein A se Z tak ke folders nahi mile.")

    random.seed(SEED)
    hands = mp.solutions.hands.Hands(
        static_image_mode=True, max_num_hands=1, min_detection_confidence=0.5
    )

    samples = []
    for label in labels:
        folder = os.path.join(DATA_DIR, label)
        files = sorted(os.listdir(folder))
        random.shuffle(files)
        kept = 0
        for name in files:
            if kept >= PER_CLASS:
                break
            img = cv2.imread(os.path.join(folder, name))
            if img is None:
                continue
            result = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
            if not result.multi_hand_landmarks:
                continue
            vector = normalize(result.multi_hand_landmarks[0].landmark)
            samples.append({"label": label, "vector": vector})
            kept += 1
        print(f"{label}: {kept} samples")
    hands.close()

    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(samples, f, separators=(",", ":"))
    print("Total samples:", len(samples))


if __name__ == "__main__":
    main()
