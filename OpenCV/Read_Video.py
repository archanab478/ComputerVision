import cv2

read_video = cv2.VideoCapture("C:\\Users\\Archana\\Documents\\Personal\\Anand weddding\\videos\\02 Mahila Sangeet.mp4")

ret = True
while ret:  
    ret, frame = read_video.read()  
    
    if ret:  
        cv2.imshow("Video Frame", frame)  
        
        if cv2.waitKey(25) & 0xFF == ord('q'):   #0xFF is a hexadecimal number, Hex FF = decimal 255, In binary: 11111111  It represents 8 bits all set to 1
              break
        '''ord() returns the ASCII value of a character 
            'q' → ASCII value = 113 
            key = cv2.waitKey(1)
                Returns an integer key code
                Depends on:
                    OS
                    Keyboard
                OpenCV backend

                On many systems, the value contains extra higher-order bits key = 1048689
                cv2.waitKey(1) & 0xFF
                & is a bitwise AND
                0xFF masks the last 8 bits only
                Removes unwanted higher-order bits
            Example
            key = 1048689        → 0001000000000000110001
            key & 0xFF          → 01110001  (113)
            ✔ Now it matches ASCII codes
            5. Full Meaning of the Expression
            if cv2.waitKey(1) & 0xFF == ord('q'):
            Means:
                “If the key pressed is ‘q’, then execute the block.”
            6. Why not just write == 'q'?
            Because:
                cv2.waitKey() returns an integer
                Keyboard characters must be compared using ASCII values
            Incorrect:
            cv2.waitKey(1) == 'q'
            ✔ Correct:
            cv2.waitKey(1) & 0xFF == ord('q')'''

              
read_video.release()
cv2.destroyAllWindows()