import cv2

image = cv2.imread("openCV\ironMan.jpg")
image2 = cv2.imread("openCV\ironMan.jpg")
image3 = cv2.imread("openCV\ironMan.jpg")

imageCircle = cv2.circle(image, (350, 250), 100, (0, 0, 255), 1)
cv2.imwrite("ironManCircle.jpg", imageCircle)
cv2.imshow("Iron Man Circle", imageCircle)
cv2.waitKey(0)

imageLine = cv2.line(image2, (355, 0), (710, 444), (0, 255, 0), 5)
cv2.imwrite("ironManLine.jpg", imageLine)
cv2.imshow("Iron Man Line", imageLine)
cv2.waitKey(0)

imageLine2 = cv2.line(image2, (0,444), (710, 444), (0, 255, 0), 5)
cv2.imwrite("ironManLine.jpg", imageLine)
cv2.imshow("Iron Man Line", imageLine)
cv2.waitKey(0)

imageLine3 = cv2.line(image2, (355, 0), (0, 444), (0, 255, 0), 5)
cv2.imwrite("ironManLine.jpg", imageLine)
cv2.imshow("Iron Man Line", imageLine)
cv2.waitKey(0)
