# https://docs.opencv.org/3.4/d4/d73/tutorial_py_contours_begin.html

import cv2
import numpy as np  
import os
image_path = os.path.join('.','OpenCV/data','birds.jpg')
img = cv2.imread(image_path)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
# Draw all contours
for cnt in contours:
    if cv2.contourArea(cnt)>50:
        #cv2.drawContours(img, cnt, -1, (0,255,0), 1)
        cv2.boundingRect(cnt)
        x,y,w,h = cv2.boundingRect(cnt)
        cv2.rectangle(img, (x,y), (x+w, y+h), (0,255,0), 2)

cv2.imshow("Original Image", img)
cv2.imshow("Gray Image", gray)
cv2.imshow("Thresholded Image", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()