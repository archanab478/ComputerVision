import cv2

reda_webcam = cv2.VideoCapture(0)
ret = True
while ret:
    ret, frame = reda_webcam.read()  
    
    if ret:  
        cv2.imshow("Webcam Frame", frame)  
        
        if cv2.waitKey(25) & 0xFF == ord('q'):  
            break
reda_webcam.release()
cv2.destroyAllWindows()