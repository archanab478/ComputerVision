import cv2
import os
image_path = os.path.join('.','OpenCV/data','life.jpg') 
resize_image =  cv2.imread(image_path)
resized_image = cv2.resize(resize_image, (400,200))
print("Original image size",resize_image.shape)
print("Resized Image size", resized_image.shape)
cv2.imshow("original Image", resize_image)    
cv2.imshow("Resized Image", resized_image)      
cv2.waitKey(0)
cv2.destroyAllWindows()