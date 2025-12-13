import cv2
import os
resize_image =  cv2.imread("C:\\Users\\Archana\\Pictures\\Saibaba.jpg")
resized_image = cv2.resize(resize_image, (600,400))
print("Original image size",resize_image.shape)
print("Resized Image size", resized_image.shape)
cv2.imshow("original Image", resize_image)    
cv2.imshow("Resized Image", resized_image)      
cv2.waitKey(0)
cv2.destroyAllWindows()