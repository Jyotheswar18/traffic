import os
import cv2
import csv
import argparse
import json
from datetime import datetime
from ultralytics import YOLO

# Safe OCR import
try:
    from ocr_plate import ocr_from_image
except:
    def ocr_from_image(img):
        return ("", 0.0)

# ---------- OUTPUT CONFIG ----------
OUT_EVIDENCE = "outputs/evidence"
OUT_LOGS = "outputs/logs"

os.makedirs(OUT_EVIDENCE, exist_ok=True)
os.makedirs(OUT_LOGS, exist_ok=True)

LOG_CSV = os.path.join(OUT_LOGS, "violations.csv")
PROGRESS_FILE = os.path.join(OUT_LOGS, "progress.json")

CSV_HEADER = [
    "timestamp", "source", "frame", "object_id", "vehicle_type",
    "plate_text", "helmet_violation", "triple_riding",
    "signal_jumping", "overspeeding", "speed_kmph", "evidence_image"
]


# ---------- PROGRESS TRACKING ----------
def update_progress(status, frame=0, total=0):
    data = {
        "status": status,
        "frame": frame,
        "total": total
    }
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f)


# ---------- CSV ----------
def init_log():
    if not os.path.exists(LOG_CSV) or os.path.getsize(LOG_CSV) == 0:
        with open(LOG_CSV, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER)


def log_row(row):
    with open(LOG_CSV, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)


# ---------- MODEL ----------
model = YOLO("yolov8n.pt")


def save_crop(frame, box):
    x1, y1, x2, y2 = box
    crop = frame[y1:y2, x1:x2]

    filename = f"obj_{datetime.now().strftime('%H%M%S%f')}.jpg"
    path = os.path.join(OUT_EVIDENCE, filename)

    cv2.imwrite(path, crop if crop.size else frame)
    return path


# ---------- PROCESS SINGLE FILE ----------
def process_file(source):
    print("\n🚀 Processing:", source)

    source = os.path.abspath(source)

    if not os.path.exists(source):
        print("❌ File not found:", source)
        update_progress("error", 0, 0)
        return

    ext = source.lower().split('.')[-1]

    init_log()

    # ---------- IMAGE ----------
    if ext in ["jpg", "jpeg", "png"]:
        update_progress("processing", 0, 1)

        frame = cv2.imread(source)

        if frame is None:
            print("❌ Cannot read image")
            update_progress("error", 0, 0)
            return

        results = model(frame)[0]

        for i, box in enumerate(results.boxes):
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            crop = frame[y1:y2, x1:x2]
            plate_text, _ = ocr_from_image(crop)

            row = [
                datetime.now(),
                source,
                0,
                i,
                "vehicle",
                plate_text,
                False,
                False,
                False,
                False,
                "",
                save_crop(frame, [x1, y1, x2, y2])
            ]

            log_row(row)

        update_progress("completed", 1, 1)
        print("✅ Image processed")

    # ---------- VIDEO ----------
    else:
        cap = cv2.VideoCapture(source)

        if not cap.isOpened():
            print("❌ Cannot open video")
            update_progress("error", 0, 0)
            return

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        update_progress("processing", 0, total_frames)

        print("✅ Video opened. Total frames:", total_frames)

        frame_count = 0

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            frame_count += 1

            # 🔥 Update progress LIVE
            update_progress("processing", frame_count, total_frames)

            print("Frame:", frame_count)

            results = model(frame)[0]

            for i, box in enumerate(results.boxes):
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                row = [
                    datetime.now(),
                    source,
                    frame_count,
                    i,
                    "vehicle",
                    "",
                    False,
                    False,
                    False,
                    False,
                    "",
                    save_crop(frame, [x1, y1, x2, y2])
                ]

                log_row(row)

        cap.release()

        update_progress("completed", frame_count, total_frames)
        print("🎯 Video Detection Done. Frames:", frame_count)


# ---------- MAIN ----------
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=str, required=True)
    parser.add_argument("--type", type=str, default="video")

    args = parser.parse_args()

    process_file(args.source)

    print("✅ Detection Completed")