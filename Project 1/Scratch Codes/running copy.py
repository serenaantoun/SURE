import cv2
import numpy as np

# Create a blank image
image_size = (500, 500)
img = np.zeros((image_size[0], image_size[1], 3), np.uint8)

# Generate random contours
num_contours = 5
contours = []
for _ in range(num_contours):
    num_points = np.random.randint(10, 20)  # Random number of points for each contour
    contour_points = np.random.randint(50, high=image_size[0] - 50, size=(num_points, 2))  # Random (x, y) points
    contour_points = contour_points.reshape((-1, 1, 2))
    contours.append(contour_points)

# Define colors for contours
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

# Draw contours on the image
for i, contour in enumerate(contours):
    cv2.drawContours(img, [contour], -1, colors[i % len(colors)], 2)

# Display the image with contours
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
