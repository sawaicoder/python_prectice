# import cv2
# cap=cv2.VideoCapture(0)
# while True:
#     ret,frame=cap.read()
#     gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     if ret:
#         cv2.imshow("camera",gray)
#     key_pressed=cv2.waitKey(1) &0xff
#     if key_pressed==ord('q'):
#         break
# cv2.destroyAllWindows()



import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Camera not working")
        break
    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imshow("camera", gray)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
