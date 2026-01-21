import cv2
img=cv2.imread("example.jpg")

if img is None:
    print("image is not found")
else:
    print("image is loaded")
    cv2.imshow("Image",img)
    cv2.waitKey(0)
    cv2.COLOR_BGR2GRAY