import cv2
import os
image_path = os.path.join('.','OpenCV/data','life.jpg')
img = cv2.imread(image_path)
print("Original image size:", img.shape)
cropped_img = img[0:500, 0:400]
cv2.imshow("Cropped Image", cropped_img)
cv2.waitKey(0)
cv2.destroyAllWindows()