import cv2

img = cv2.imread(r"lecture 1\ansh.jpg")

resizing = cv2.resize(img, (640, 480))
greyscale = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(img, (5, 5), 0)
edge = cv2.Canny(img, 100, 200)

cv2.imshow("Original", img)
cv2.imshow("Resizing", resizing)
cv2.imshow("Greyscale", greyscale)
cv2.imshow("Blur", blur)
cv2.imshow("Edge", edge)
cv2.waitKey(0)
cv2.destroyAllWindows()