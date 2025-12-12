import cv2

read_video = cv2.VideoCapture("C:\\Users\\Archana\\Documents\\Personal\\Anand weddding\\videos\\02 Mahila Sangeet.mp4")

ret = True
while ret:  
    ret, frame = read_video.read()  
    
    if ret:  
        cv2.imshow("Video Frame", frame)  
        
        if cv2.waitKey(25) & 0xFF == ord('q'):  
            break   
read_video.release()
cv2.destroyAllWindows()