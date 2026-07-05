import cv2

cap = cv2.VideoCapture(0)

ret, frame = cap.read()

if not ret:
    print("Failed to access webcam!")
    exit()

bbox = cv2.selectROI("Select Object", frame, False)
cv2.destroyWindow("Select Object")

tracker = cv2.TrackerCSRT_create()

tracker.init(frame, bbox)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    success, bbox = tracker.update(frame)

    if success:
        x, y, w, h = [int(v) for v in bbox]

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.putText(frame, "Tracking...", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Lost Target!", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Object Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()