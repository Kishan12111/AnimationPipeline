import cv2
import numpy as np

def render(data, output="output.mp4"):
    width = data["width"]
    height = data["height"]

    out = cv2.VideoWriter(
        output,
        cv2.VideoWriter_fourcc(*"mp4v"),
        24,
        (width, height)
    )

    for i in range(60):
        frame = np.zeros((height, width, 3), dtype=np.uint8)

        for p in data["Panels"]:
            x1, y1, x2, y2 = p["bbox"]
            cv2.rectangle(frame,(x1,y1),(x2,y2),(255,255,255),2)

        out.write(frame)

    out.release()