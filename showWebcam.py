import cv2
video=cv2.VideoCapture(0)
while True:
    ret,frame=video.read()

    if not ret:
        print("something went wrong")
        break
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    frame=cv2.flip(frame,1)
    cv2.imshow("Webcam",gray)

    if cv2.waitKey(1)&0xff==ord('s'):
        break
video.release()
cv2.destroyAllWindows()

