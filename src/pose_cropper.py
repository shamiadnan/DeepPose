# Implement Pose Cropper

import cv2
import numpy as np


def crop_person(frame, results, padding_ratio=0.15):

    if results.pose_landmarks is None:
        return frame

    h, w, _ = frame.shape

    x = []
    y = []

    for lm in results.pose_landmarks.landmark:

        # Ignore invisible landmarks
        if lm.visibility < 0.5:
            continue

        x.append(lm.x * w)
        y.append(lm.y * h)

    if len(x) < 10:
        return frame

    xmin = int(min(x))
    xmax = int(max(x))

    ymin = int(min(y))
    ymax = int(max(y))

    width = xmax - xmin
    height = ymax - ymin

    if width <= 0 or height <= 0:
        return frame

    # Dynamic Padding

    pad_x = int(width * padding_ratio)
    pad_y = int(height * padding_ratio)

    xmin -= pad_x
    xmax += pad_x

    ymin -= pad_y
    ymax += pad_y

    xmin = max(0, xmin)
    ymin = max(0, ymin)

    xmax = min(w, xmax)
    ymax = min(h, ymax)

    width = xmax - xmin
    height = ymax - ymin
    
    # Convert to Square

    side = max(width, height)

    cx = (xmin + xmax) // 2
    cy = (ymin + ymax) // 2

    xmin = cx - side // 2
    xmax = cx + side // 2

    ymin = cy - side // 2
    ymax = cy + side // 2

    xmin = max(0, xmin)
    ymin = max(0, ymin)

    xmax = min(w, xmax)
    ymax = min(h, ymax)

    crop = frame[ymin:ymax, xmin:xmax]

    if crop.size == 0:
        return frame

    return crop