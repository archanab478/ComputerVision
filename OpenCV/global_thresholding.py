# https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html

import cv2
import os       
import matplotlib.pyplot as plt

image_path = os.path.join('.','OpenCV/data','deer.jpg')
img = cv2.imread(image_path,0)  # Read the image in grayscale  

_, thresh_binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Binary Threshold", thresh_binary)
thresh = cv2.blur(thresh_binary,(10,10))
_, thresh_binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Blurred Binary Threshold", thresh)
_, thresh_binary_inv = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)
_, thresh_trunc = cv2.threshold(img, 127, 255, cv2.THRESH_TRUNC)
_, thresh_tozero = cv2.threshold(img, 127, 255, cv2.THRESH_TOZERO)
_, thresh_tozero_inv = cv2.threshold(img, 127, 255, cv2.THRESH_TOZERO_INV) 

#adaptive Thresholding

# Mean Adaptive Thresholding
adaptive_thresh_mean = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
# Gaussian Adaptive Thresholding    
adaptive_thresh_gaussian = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)

# Otsu's Binarization
_, otsu_thresh = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)    


# cv2.imshow("Original Image", img)
# cv2.imshow("Binary Threshold", thresh_binary)
# cv2.imshow("Binary Inverse Threshold", thresh_binary_inv)
# cv2.imshow("Truncated Threshold", thresh_trunc)
# cv2.imshow("To Zero Threshold", thresh_tozero)
# cv2.imshow("To Zero Inverse Threshold", thresh_tozero_inv)

images = [img, thresh_binary, thresh_binary_inv, thresh_trunc, thresh_tozero, thresh_tozero_inv]
titles = ['Original Image', 'Binary Threshold', 'Binary Inverse Threshold', 'Truncated Threshold', 'To Zero Threshold', 'To Zero Inverse Threshold']
for i in range(6):
    plt.subplot(2,3,i+1),plt.imshow(images[i],'gray',vmin=0,vmax=255)
    plt.title(titles[i])
    plt.xticks([]),plt.yticks([])
 
plt.show()

cv2.imshow("Adaptive Mean Threshold", adaptive_thresh_mean)
cv2.imshow("Adaptive Gaussian Threshold", adaptive_thresh_gaussian) 
cv2.imshow("Otsu's Threshold", otsu_thresh)

# show all windows together in matrix form

#cv2.imshow("All Thresholds", cv2.hconcat([thresh_binary, thresh_binary_inv, thresh_trunc, thresh_tozero, thresh_tozero_inv, adaptive_thresh_mean, adaptive_thresh_gaussian, otsu_thresh]))  


cv2.waitKey(0)  
cv2.destroyAllWindows()
