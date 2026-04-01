from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_object(image):
    results = model(image, conf=0.1)

    best_box = None
    max_area = 0

    h_img, w_img = image.shape[:2]

    for r in results:
        boxes = r.boxes.xyxy

        for box in boxes:
            x1, y1, x2, y2 = map(int, box)

            # center filtering
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            if not (w_img * 0.2 < center_x < w_img * 0.8 and h_img * 0.2 < center_y < h_img * 0.8):
                continue

            area = (x2 - x1) * (y2 - y1)

            if area > max_area:
                max_area = area
                best_box = (x1, y1, x2, y2)

    return best_box
