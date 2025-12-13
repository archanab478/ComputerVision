# https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html

# it averages the value of each pixel with the values of its neighbors, resulting in a smoothing effect that reduces noise and detail in the image.

import cv2
import os
image_path = os.path.join('.','OpenCV/data','life.jpg')
img = cv2.imread(image_path)
print("Original image size:", img.shape)
k_size = 15
#Applying blur
blur = cv2.blur(img, (k_size,k_size))
# Applying Gaussian Blur
gaussian_blur = cv2.GaussianBlur(img, (k_size, k_size), 0)
# Applying Median Blur  
median_blur = cv2.medianBlur(img, k_size)
# Applying Bilateral Filter

bilateral_filter = cv2.bilateralFilter(img, k_size, 75, 75)
cv2.imshow("Original Image", img)
cv2.imshow("Averaging Blur", blur)
cv2.imshow("Gaussian Blur", gaussian_blur)
cv2.imshow("Median Blur", median_blur)
cv2.imshow("Bilateral Filter", bilateral_filter)

cv2.waitKey(0)
cv2.destroyAllWindows()