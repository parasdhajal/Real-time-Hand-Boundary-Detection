from enum import Enum
import cv2
import numpy as np


class DetectionMode(Enum):
    SIMPLE = 1
    HULL = 2


def detect_hand_mask(frame):
    ycrcb = cv2.cvtColor(frame, cv2.COLOR_BGR2YCrCb)
    lower_y = np.array([0, 133, 77], dtype=np.uint8)
    upper_y = np.array([255, 173, 127], dtype=np.uint8)
    mask_y = cv2.inRange(ycrcb, lower_y, upper_y)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_h = np.array([0, 30, 60], dtype=np.uint8)
    upper_h = np.array([20, 150, 255], dtype=np.uint8)
    lower_h2 = np.array([160, 30, 60], dtype=np.uint8)
    upper_h2 = np.array([179, 150, 255], dtype=np.uint8)
    mask_h = cv2.inRange(hsv, lower_h, upper_h) | cv2.inRange(hsv, lower_h2, upper_h2)
    mask = cv2.bitwise_or(mask_y, mask_h)
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    return mask


def largest_contour_from_mask(mask):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    largest = max(contours, key=cv2.contourArea)
    if cv2.contourArea(largest) < 500:
        return None
    return largest


def estimate_fingertip(contour):
    if contour is None or len(contour) == 0:
        return None
    x, y, w, h = cv2.boundingRect(contour)
    roi_mask = np.zeros((h, w), dtype=np.uint8)
    shifted = contour - np.array([[[x, y]]])
    cv2.drawContours(roi_mask, [shifted], -1, 255, thickness=-1)
    dist = cv2.distanceTransform(roi_mask, cv2.DIST_L2, 3)
    _, _, _, maxLoc = cv2.minMaxLoc(dist)
    pcx, pcy = maxLoc[0] + x, maxLoc[1] + y
    hull_pts = cv2.convexHull(contour, returnPoints=True)
    if hull_pts is None or len(hull_pts) == 0:
        return None
    pts = hull_pts.reshape(-1, 2)
    center = np.array([pcx, pcy], dtype=np.float32)
    dists = np.linalg.norm(pts - center, axis=1)
    idx = int(np.argmax(dists))
    tip = tuple(int(v) for v in pts[idx])
    return tip
