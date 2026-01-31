import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_people_stream(video_path):
    cap = cv2.VideoCapture(video_path)
    unique_ids = set()

    if not cap.isOpened():
        return

    while True:
        ret, frame = cap.read()

        # 🔴 STOP completely when video ends
        if not ret:
            break

        results = model.track(
            frame,
            persist=True,
            conf=0.3,
            iou=0.5,
            classes=[0],
            verbose=False
        )

        if results and results[0].boxes.id is not None:
            boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
            ids = results[0].boxes.id.cpu().numpy().astype(int)

            for box, track_id in zip(boxes, ids):
                unique_ids.add(track_id)
                cv2.rectangle(
                    frame,
                    (box[0], box[1]),
                    (box[2], box[3]),
                    (0, 255, 0),
                    2
                )
                cv2.putText(
                    frame,
                    f"ID {track_id}",
                    (box[0], box[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        yield frame, len(unique_ids)

    cap.release()
