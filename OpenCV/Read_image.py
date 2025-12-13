import cv2
import os
image_path = os.path.join('.','OpenCV/data','deer.jpg') 
read_image = cv2.imread(image_path)
cv2.imshow("Reading Image", read_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
