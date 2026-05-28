import cv2
from ultralytics import YOLO


model = YOLO("yolov8n.pt")


cap = cv2.VideoCapture("traffic.mp4")
vehicle_classes = [2, 3, 5, 7]  


print("Starting YOLO detection... Press Q to stop")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    vehicle_count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls in vehicle_classes and conf > 0.4:
                vehicle_count += 1

             
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                label = f"Vehicle {conf:.2f}"

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, label, (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    cv2.putText(frame, f"Vehicles: {vehicle_count}",
                (20, 50), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,255,0), 3)

    cv2.imshow("YOLO Traffic Detection", frame)

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()