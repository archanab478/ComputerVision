import cv2
import os
import numpy as np
import mediapipe as mp

# read image
output_dir = "C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\Project - Face Anonymizer\\output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
img_path = "C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\OpenCV\\data\\player.jpg"
img = cv2.imread(img_path)
H, W, _ = img.shape
# detect faces

mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    out  = face_detection.process(img_rgb)
    if out.detections:
        for detection in out.detections:
            bboxC = detection.location_data.relative_bounding_box
            
            x1, y1, w,h = bboxC.xmin, bboxC.ymin, bboxC.width, bboxC.height
            x1, y1, w, h = int(x1 * W), int(y1 * H), int(w * W), int(h * H)

            img = cv2.rectangle(img, (x1, y1), (x1 + w, y1 + h), (0, 255, 0), 2 )
            
            # blur faces
            img[y1:y1+h,x1:x1+w,:] = cv2.blur(img[y1:y1+h,x1:x1+w,:],(50,50))



# save image
cv2.imwrite("C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\Project - Face Anonymizer\\output\\anonymized_image.jpg", img)
cv2.imshow("Image", img)
cv2.waitKey(0)  
cv2.destroyAllWindows()