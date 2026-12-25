"""Local browser interface for the traffic or static gesture project."""
import base64
import threading
from pathlib import Path

import cv2
import numpy as np
from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parent
MODE = (ROOT / "mode.txt").read_text().strip()
app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 6 * 1024 * 1024
lock = threading.Lock()
model = None
hands = None
samples_file = ROOT / "gesture_samples.npz"
samples = []
labels = []
if MODE == "signs" and samples_file.exists():
    with np.load(samples_file, allow_pickle=False) as data:
        samples = list(data["X"])
        labels = list(data["labels"])


@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")


@app.get("/config")
def config():
    return jsonify(mode=MODE, samples={c: labels.count(c) for c in "ABCDE"})


def hand_features(landmarks):
    p = np.array([[v.x, v.y, v.z] for v in landmarks], dtype=np.float32)
    p -= p[0].copy()
    return (p / max(float(np.linalg.norm(p, axis=1).max()), 1e-6)).flatten()


@app.post("/frame")
def process():
    global model, hands
    body = request.get_json(silent=True) or {}
    try:
        raw = base64.b64decode(body.get("image", "").split(",")[-1], validate=True)
        frame = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
        if frame is None:
            raise ValueError("Invalid image")
        with lock:
            if MODE == "traffic":
                if model is None:
                    from ultralytics import YOLO
                    model = YOLO(str(ROOT / "yolov8n.pt") if (ROOT / "yolov8n.pt").exists() else "yolov8n.pt")
                result = model.predict(frame, classes=[2, 3, 5, 7], conf=.35, verbose=False)[0]
                count = len(result.boxes)
                view = result.plot()
                info = {"vehicles": count, "density": "Low" if count < 4 else "Medium" if count < 8 else "High"}
            else:
                import mediapipe as mp
                if hands is None:
                    hands = mp.solutions.hands.Hands(max_num_hands=1,
                        min_detection_confidence=.6, min_tracking_confidence=.6)
                result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                view = frame
                info = {"prediction": "No hand", "samples": {c: labels.count(c) for c in "ABCDE"}}
                if result.multi_hand_landmarks:
                    hand = result.multi_hand_landmarks[0]
                    point = hand_features(hand.landmark)
                    mp.solutions.drawing_utils.draw_landmarks(view, hand, mp.solutions.hands.HAND_CONNECTIONS)
                    label = body.get("label")
                    if label in list("ABCDE"):
                        samples.append(point)
                        labels.append(label)
                        np.savez(samples_file, X=np.asarray(samples), labels=np.asarray(labels))
                        info["prediction"] = "Saved " + label
                        info["samples"] = {c: labels.count(c) for c in "ABCDE"}
                    elif samples:
                        distance = np.linalg.norm(np.asarray(samples) - point, axis=1)
                        info["prediction"] = str(labels[int(np.argmin(distance))])
                    else:
                        info["prediction"] = "Collect samples first"
            ok, encoded = cv2.imencode(".jpg", view)
            if not ok:
                raise ValueError("Could not encode image")
            info["image"] = "data:image/jpeg;base64," + base64.b64encode(encoded).decode("ascii")
            return jsonify(info)
    except Exception as exc:
        return jsonify(error=str(exc)), 400


if __name__ == "__main__":
    print("Open http://127.0.0.1:5000 in your browser. Press Ctrl+C to stop.")
    app.run(host="127.0.0.1", port=5000, threaded=False)
