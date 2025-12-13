import cv2

read_image = cv2.imread("C:\\Users\\Archana\\Pictures\\Saibaba.jpg")
cv2.imshow("Reading Image", read_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
