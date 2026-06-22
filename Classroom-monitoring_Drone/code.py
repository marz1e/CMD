import cv2

cap = cv2.VideoCapture("udp://0.0.0.0:11111?overrun_nonfatal=1&fifo_size=50000000")

while True:
    ret, frame = cap.read()

    if frame is not None:
        cv2.imshow("Tello Video", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()