##Face detection and tracking
'''
import cv2

alg = "haarcascade_frontalface_default.xml.xml"

haar_cascade = cv2.CascadeClassifier(alg)

cam = cv2.VideoCapture(0)

while True:
    ret,img = cam.read()
    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face = haar_cascade.detectMultiScale(grayImg,1.3,4)
    for (x,y,w,h) in face:
        cv2.rectangle(img,(x,y),(x+w,y+h), (0,255,0),5)
    cv2.imshow("FaceDetection",img)
    key = cv2.waitKey(10)
    if key == 27:
        break
cam.release()
cv2.destroyAllWindows()
'''


import cv2

# FIX 1: Use the internal OpenCV path so it always finds the XML file
alg =  cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
haar_cascade = cv2.CascadeClassifier(alg)

# Check if the classifier loaded correctly
if haar_cascade.empty():
    print("Error: Could not load the Haar Cascade XML file.")
    exit()

# FIX 2: Use 0 for the default webcam
cam = cv2.VideoCapture(0)

while True:
    ret, img = cam.read()
    
    # FIX 3: Safety check to ensure the camera is actually working
    if not ret or img is None:
        print("Error: Could not read from camera.")
        break
    
    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # This will no longer crash because we verified the classifier above
    face = haar_cascade.detectMultiScale(grayImg, 1.3, 4)
    
    for (x, y, w, h) in face:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 5)
        
    cv2.imshow("FaceDetection", img)
    
    key = cv2.waitKey(10)
    if key == 27: # ESC key
        break

cam.release()
cv2.destroyAllWindows()
