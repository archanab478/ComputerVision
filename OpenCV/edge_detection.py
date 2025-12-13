#https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html
#https://docs.opencv.org/4.x/d2/d2c/tutorial_sobel_derivatives.html
#Hysteresis Thresholding 
#https://docs.opencv.org/4.x/d9/d61/tutorial_py_morphological_ops.html
import cv2
import os
import numpy as np
image_path = os.path.join('.','OpenCV/data','player.jpg')

img = cv2.imread(image_path)
print("Original image size:", img.shape)
edge_img = cv2.Canny(img,50,200)
img_edge_d=cv2.dilate(edge_img, np.ones((3,3),np.uint8), iterations=1)
img_edge_e=cv2.erode(img_edge_d, np.ones((3,3),np.uint8), iterations=1)

img_edge_opening=cv2.morphologyEx(edge_img, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
img_edge_closing=cv2.morphologyEx(edge_img, cv2.MORPH_CLOSE, np.ones((3,3),np.uint8))
cv2.imshow("Original Image", img)
cv2.imshow("Edge Detected Image", edge_img) 
cv2.imshow("Dilated Edge Image", img_edge_d)
cv2.imshow("Eroded Edge Image", img_edge_e)
cv2.imshow("Opening Edge Image", img_edge_opening)
cv2.imshow("Closing Edge Image", img_edge_closing)
cv2.waitKey(0)
cv2.destroyAllWindows()