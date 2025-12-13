import cv2
from util import get_limits
from PIL import Image
yellow = [0, 255, 255] # in BGR colorspace
lower_limit, upper_limit = get_limits(yellow)
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)  
    mask = cv2.inRange(hsvImage, lower_limit, upper_limit)

    mask_ = Image.fromarray(mask) # converting to PIL image
    #mask_.show()  # displaying the PIL image
    bbox = mask_.getbbox() # getting the bounding box coordinates
    #print(bbox) # printing the bounding box coordinates
    if bbox:
        x1, y1, x2, y2 = bbox
        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
        #cv2.imshow('frame', frame)  

    cv2.imshow('frame',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break   
cap.release()
cv2.destroyAllWindows()