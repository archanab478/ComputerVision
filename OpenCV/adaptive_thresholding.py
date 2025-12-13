# https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html


import cv2
import os       
import matplotlib.pyplot as plt

image_path = os.path.join('.','OpenCV/data','handwriting.jpg')
img = cv2.imread(image_path,0)  # Read the image in grayscale  
#simple Thresholding
_, thresh_binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Binary Threshold", thresh_binary)

#adaptive Thresholding

# Mean Adaptive Thresholding
adaptive_thresh_mean = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 21, 30)
# Gaussian Adaptive Thresholding    
adaptive_thresh_gaussian = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 30)

# Otsu's Binarization
_, otsu_thresh = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)    




cv2.imshow("Adaptive Mean Threshold", adaptive_thresh_mean)
cv2.imshow("Adaptive Gaussian Threshold", adaptive_thresh_gaussian) 
cv2.imshow("Otsu's Threshold", otsu_thresh)



cv2.waitKey(0)  
cv2.destroyAllWindows()
