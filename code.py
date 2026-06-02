import cv2
from ultralytics import YOLO

a = YOLO('yolov8n.pt')
b = cv2.VideoCapture("c4.mp4")

if not b.isOpened():
    print("Error")
    exit()

while True:
    c, d = b.read()
    if not c:
        break

    e = a(d)

    for f in e:
        for g in f.boxes:
            h = int(g.cls)
            if a.names[h] == 'car':
                i, j, k, l = map(int, g.xyxy[0])
                cv2.rectangle(d, (i, j), (k, l), (0, 255), 2)
                cv2.putText(d, car, (i, j - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow('Car Detection', d)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

b.release()
cv2.destroyAllWindows()
