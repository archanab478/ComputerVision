import cv2
import os
import numpy as np
import mediapipe as mp
import argparse


def process_img(img, face_detection):
    H, W, _ = img.shape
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
    return img

args = argparse.ArgumentParser()
# For image
#args.add_argument("--mode", default='image')
#args.add_argument("--filePath", default='C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\OpenCV\\data\\player.jpg')

# For video
#args.add_argument("--mode", default='video')  
#args.add_argument("--filePath", default='C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\OpenCV\\data\\podcast.mp4')

# For webcam
args.add_argument("--mode", default='webcam')  
#args.add_argument("--filePath", default='C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\OpenCV\\data\\podcast.mp4')



args =args.parse_args()
# read image
output_dir = "C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\Project - Face Anonymizer\\output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


# detect faces

mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    
    if args.mode == 'image':
        img_path = args.filePath
        img = cv2.imread(img_path)
        
        img = process_img (img, face_detection)
        # save image
        cv2.imwrite("C:\\Users\\Archana\\Documents\\Learning\\ComputerVision\\Project - Face Anonymizer\\output\\anonymized_image.jpg", img)

    elif args.mode in ['video']:
        
        cap = cv2.VideoCapture(args.filePath)
        ret, frame = cap.read()
        output_video = cv2.VideoWriter(os.path.join(output_dir,'video.mp4'),cv2.VideoWriter_fourcc(*'MP4V'),25, (frame.shape[1], frame.shape[0]))
        while ret:
            frame = process_img(frame, face_detection)
            output_video.write(frame)
            ret, frame = cap.read()

        cap.release()
        output_video.release()

    elif args.mode == 'webcam':
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame = process_img(frame, face_detection)
            cv2.imshow("Webcam", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
        cv2.destroyAllWindows()
        
cv2.imshow("Image", img)
cv2.waitKey(0)  
cv2.destroyAllWindows()