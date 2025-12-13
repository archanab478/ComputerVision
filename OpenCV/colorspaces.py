## Color Spaces Conversion in OpenCV : 
# https://docs.opencv.org/3.4/d8/d01/group__imgproc__color__conversions.html

import cv2
import os

img = os.path.join('.','OpenCV/data','life.jpg')
img = cv2.imread(img)
print("Original image size:", img.shape)
img_rgb =cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_grey =cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_blacknwhite =cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow("Original Image", img)
cv2.imshow("RGB Image", img_rgb)
cv2.imshow("Grey Image", img_grey)
cv2.imshow("Black and White Image", img_blacknwhite)
cv2.waitKey(0)
cv2.destroyAllWindows()