import cv2
image = cv2.imread('example.jpg')

cv2.namedWindow('LOADED IMAGE',cv2.WINDOW_NORMAL )
cv2.resizeWindow('LOADED IMAGE',800,500)

cv2.imshow('LOADED IMAGE',image)

cv2.waitkey(0)
cv2.destroyAllWindows()

print(f"IMAGE DIMNESIONS: {image.shape}")
