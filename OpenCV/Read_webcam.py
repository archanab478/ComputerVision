import cv2

webcam = cv2.VideoCapture(0)
while True:
    ret, frame = webcam.read()
    if ret:
        cv2.imshow("Webcam Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break   
webcam.release()
cv2.destroyAllWindows()