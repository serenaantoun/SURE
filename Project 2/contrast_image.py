import cv2
from matplotlib import pyplot as plt

image_gray = cv2.imread("ACF.jpg", cv2.IMREAD_GRAYSCALE)


plt.imshow(image_gray, cmap = 'gray')
plt.axis('off')  # Hide the axes
plt.show()
