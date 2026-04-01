import numpy as np
import cv2
import os
from app.services.yolo import detect_object
from app.services.measurement import calculate_height

# 🔥 FIXED PATH
OUTPUT_DIR = "/Users/harshitakanwarrathod/Desktop/MeasureLens/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# -------- ORDER POINTS --------
def order_points(pts):
    pts = pts.reshape(4, 2)
    rect = np.zeros((4, 2), dtype="float32")

    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]

    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]

    return rect


# -------- TRANSFORM --------
def four_point_transform(image, pts):
    rect = order_points(pts)
    (tl, tr, br, bl) = rect

    widthA = np.linalg.norm(br - bl)
    widthB = np.linalg.norm(tr - tl)
    maxWidth = int(max(widthA, widthB))

    heightA = np.linalg.norm(tr - br)
    heightB = np.linalg.norm(tl - bl)
    maxHeight = int(max(heightA, heightB))

    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]
    ], dtype="float32")

    M = cv2.getPerspectiveTransform(rect, dst)
    return cv2.warpPerspective(image, M, (maxWidth, maxHeight))


# -------- A4 DETECTION --------
def detect_a4(contours):
    best_contour = None
    best_diff = float("inf")

    for cnt in contours[:10]:
        approx = cv2.approxPolyDP(cnt, 0.02 * cv2.arcLength(cnt, True), True)

        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(approx)

            if w == 0 or h == 0:
                continue

            ratio = max(h, w) / min(h, w)
            diff = abs(ratio - 1.414)

            if diff < best_diff:
                best_diff = diff
                best_contour = approx

    return best_contour


# -------- MAIN --------
def process_image(file):
    contents = file.file.read()
    image = cv2.imdecode(np.frombuffer(contents, np.uint8), cv2.IMREAD_COLOR)

    if image is None:
        return "Invalid image"

    # Resize
    h_img, w_img = image.shape[:2]
    if w_img > 800:
        scale = 800 / w_img
        image = cv2.resize(image, (800, int(h_img * scale)))

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)

    a4_contour = detect_a4(contours)

    if a4_contour is None:
        return "A4 not detected"

    # Debug A4
    debug = image.copy()
    cv2.drawContours(debug, [a4_contour], -1, (0, 255, 0), 3)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "debug_a4.jpg"), debug)

    # Transform
    warped = four_point_transform(image, a4_contour)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "warped.jpg"), warped)

    # -------- YOLO --------
    box = detect_object(warped)

    # -------- FALLBACK --------
    if box is None:
        gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)
        thresh = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            11,
            2
        )

        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours = sorted(contours, key=cv2.contourArea, reverse=True)

        for cnt in contours:
            area = cv2.contourArea(cnt)

            if area < 200:
                continue

            x1, y1, w1, h1 = cv2.boundingRect(cnt)

            if h1 > warped.shape[0] * 0.8:
                continue

            box = (x1, y1, x1 + w1, y1 + h1)
            break

    if box is None:
        return "Object not detected"

    x1, y1, x2, y2 = box

    # Debug object
    debug_obj = warped.copy()
    cv2.rectangle(debug_obj, (x1, y1), (x2, y2), (0, 0, 255), 2)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "debug_object.jpg"), debug_obj)

    # Measurement
    a4_height_pixels = warped.shape[0]
    object_height_pixels = y2 - y1

    height_cm = calculate_height(a4_height_pixels, object_height_pixels)

    return f"Object height: {height_cm} cm"
