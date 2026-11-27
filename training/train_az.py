"""
A-Z dataset ki accuracy check karta hai.

Input : models/az_dataset.json (extract_az.py ka output)
Output: console mein accuracy aur har letter ki report
"""
import json
import os

import numpy as np
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier

DATA_FILE = "models/az_dataset.json"


def main():
    if not os.path.isfile(DATA_FILE):
        raise SystemExit("models/az_dataset.json nahi mili. Pehle extract_az.py chalayein.")

    with open(DATA_FILE, encoding="utf-8") as f:
        data = json.load(f)

    X = np.array([d["vector"] for d in data], dtype=np.float32)
    y = np.array([d["label"] for d in data])
    print(f"Total samples: {len(X)}  Letters: {len(set(y))}")

    # 80% training, 20% test. Har letter ka 20% test mein jayega.
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    print(f"Training: {len(X_tr)}  Test: {len(X_te)}")

    # KNN: browser mein yahi tareeqa chalega
    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_tr, y_tr)
    knn_pred = knn.predict(X_te)
    print(f"\nKNN accuracy (browser mein chalega): {accuracy_score(y_te, knn_pred):.3f}")

    # MLP: chhota neural network, sirf comparison ke liye
    mlp = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=300,
                        early_stopping=True, random_state=42)
    mlp.fit(X_tr, y_tr)
    mlp_pred = mlp.predict(X_te)
    print(f"Neural network accuracy (comparison): {accuracy_score(y_te, mlp_pred):.3f}")

    print("\nHar letter ki report (KNN):")
    print(classification_report(y_te, knn_pred, zero_division=0))


if __name__ == "__main__":
    main()
