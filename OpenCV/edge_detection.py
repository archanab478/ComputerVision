#https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html
#https://docs.opencv.org/4.x/d2/d2c/tutorial_sobel_derivatives.html

import cv2
import os
image_path = os.path.join('.','OpenCV/data','player.jpg')

img = cv2.imread(image_path)
print("Original image size:", img.shape)
edge_img = cv2.Canny(img,100,200)
cv2.imshow("Original Image", img)
cv2.imshow("Edge Detected Image", edge_img) 
cv2.waitKey(0)
cv2.destroyAllWindows()