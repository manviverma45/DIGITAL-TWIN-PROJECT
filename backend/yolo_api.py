import cv2
import random
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

videos = [
    "videos/traffic_low.mp4",
    "videos/traffic_medium.mp4",
    "videos/traffic_high.mp4"
]

current_video = None
cap = None
latest_count = 0


def get_new_video():
    global cap, current_video
    current_video = random.choice(videos)
    cap = cv2.VideoCapture(current_video)


def generate_frames():
    global cap, latest_count

    get_new_video() 

    while True:
        success, frame = cap.read()

      
        if not success:
            get_new_video()
            continue

        results = model(frame)

        count = 0

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])

                
                if cls in [2, 3, 5, 7]:
                    count += 1

                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        latest_count = count

        cv2.putText(frame, f"Vehicles: {count}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        _, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def get_latest_count():
    return latest_count