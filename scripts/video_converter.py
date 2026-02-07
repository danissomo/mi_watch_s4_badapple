import cv2
import os
import json
from math import floor
from pathlib import Path  

def video_to_blob(
    video_path,
    output_dir,
    width,
    height,
    target_fps,
    jpeg_quality,
):
    os.makedirs(output_dir, exist_ok=True)

    bin_path = output_dir / "dataset.txt"
    meta_path = output_dir / "meta.txt"

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError("Cannot open video")

    source_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = source_fps / target_fps

    next_capture = 0.0
    frame_id = 0
    total_saved = 0
    offset = 0
    frames_meta = []

    with open(bin_path, "wb") as blob:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            if frame_id >= floor(next_capture):
                frame = cv2.resize(frame, (width, height))
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

                ok, encoded = cv2.imencode(
                    ".jpg", gray, [int(cv2.IMWRITE_JPEG_QUALITY), jpeg_quality]
                )
                if not ok:
                    frame_id += 1
                    continue

                data = encoded.tobytes()
                length = len(data)

                blob.write(data)
                frames_meta.append({"offset": offset, "length": length})

                offset += length
                total_saved += 1
                next_capture += frame_interval

            frame_id += 1

    cap.release()

    meta = {
        "file": "dataset.txt",
        "fps": target_fps,
        "count": total_saved,
        "frames": frames_meta,
    }

    with open(meta_path, "w") as f:
        json.dump(meta, f)

    print("Done:", total_saved, "frames")

import random
import numpy as np


def extract_random_frame(output_dir):
    meta = json.load(open(output_dir/ "meta.txt"))

    frame_info = random.choice(meta["frames"])
    path = os.path.join(output_dir, meta["file"])

    with open(path, "rb") as f:
        f.seek(frame_info["offset"])
        data = f.read(frame_info["length"])

    img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_GRAYSCALE)

    cv2.imwrite("extracted_frame.jpg", img)

if __name__ == "__main__":
    script_path = Path(__file__).resolve()  
    script_dir = script_path.parent
    script_dir_simple = Path(__file__).parent.resolve()

    video_to_blob(
        video_path= script_dir / "bad_apple.mp4",
        output_dir= script_dir.parent / "src/common",
        width=200,
        height=150,
        target_fps=10,
        jpeg_quality=20,
    )
    extract_random_frame( script_dir.parent / "src/common")
