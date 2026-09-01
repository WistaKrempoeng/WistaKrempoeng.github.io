import cv2 as cv


img = cv.imread("meme.jpg")


cv.imshow("img",img)

cv.waitKey(0)
cv.destoryALLWindows()