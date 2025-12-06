import cv2

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    data, bbox, _ = detector.detectAndDecode(frame)

    if data:
        print("\n======================")
        print(" FULL RAW QR OUTPUT ")
        print("======================")
        print(data)
        print("======================\n")

    cv2.imshow("TEST", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
