#https://docs.opencv.org/4.x/dc/da5/tutorial_py_drawing_functions.html
# 
import cv2
import os
image_path = os.path.join('.','OpenCV/data','whiteboard.jpg')
img = cv2.imread(image_path)
print("Original image size:", img.shape)
# Drawing a line
start_point = (100, 150)  
end_point = (100, 350)
color = (255, 0, 0)
thickness = 5
img_line = cv2.line(img.copy(), start_point, end_point, color, thickness)
# Drawing a rectangle
top_left = (100, 150)        
bottom_right = (150, 350)
color = (0, 255, 0)     
thickness = -1  #-1 for filled rectangle and +ve value only for border thickness
img_rectangle = cv2.rectangle(img.copy(), top_left, bottom_right, color, thickness)
# Drawing a circle
center_coordinates = (300, 150) 
radius = 40
color = (0, 0, 255)
thickness = -1  #-1 for filled rectangle and +ve value only for border thickness
img_circle = cv2.circle(img.copy(), center_coordinates, radius, color, thickness)
# write text on image
font = cv2.FONT_HERSHEY_SIMPLEX
text = "OpenCV Drawing"
org = (100, 250)
font_scale = 2
color = (255, 255, 0)
thickness = 5
img_text = cv2.putText(img.copy(), text, org, font, font_scale, color, thickness, cv2.LINE_AA)

cv2.imshow("Original Image", img)
cv2.imshow("Image with Line", img_line)
cv2.imshow("Image with Rectangle", img_rectangle)
cv2.imshow("Image with Circle", img_circle)
cv2.imshow("Image with Text", img_text)
cv2.waitKey(0)
cv2.destroyAllWindows()



