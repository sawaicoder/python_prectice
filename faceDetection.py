import cv2
video=cv2.VideoCapture(0)
face_case=cv2.CascadeClassifier(
    'haarcascade_frontalface_default.xml'
)
while True:
    ret,frame=video.read()
    if not ret:
        print("something went wrong")
        break
    gray= cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frame=cv2.flip(frame,1)
    faces=face_case.detectMultiScale(gray,1.3,5)
    for (x,y,w,h)in faces:
        cv2.rectangle(
            frame,(x,y),
            (x+w,y+h),
            (0,255,0),2
        )
    cv2.imshow("Faces",frame)
    if cv2.waitKey(1)&0xff==ord('q'):
            break
video.release()
cv2.destroyAllWindows()
