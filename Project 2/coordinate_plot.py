"""
This program reads in the ACF image and converts it to grayscale.
The gray scaled image has the inverse binary inverse threshold applied
and a contour is drawn with a minimium contour area as a constraint.
The constraint can be adjusted to omit the contour from drawing small islands.
"""
import cv2
import numpy as np
from matplotlib import pyplot as plt

# Read the original image
image = cv2.imread("ACF.jpg")

# Convert the image to grayscale
gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply CLAHE (Contrast Limited Adaptive Histogram Equalization) for better contrast
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
gray_img_clahe = clahe.apply(gray_img)

# Set threshold value and maximum pixel value
th = 80
max_val = 255

# Apply binary thresholding to the grayscale image
_, inv_binary_thresh_img = cv2.threshold(gray_img_clahe, th, max_val, cv2.THRESH_BINARY_INV)

# Find contours in the binary thresholded image
contours, _ = cv2.findContours(inv_binary_thresh_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Create a blank image for drawing contours
contour_img = np.zeros_like(image)

# Set the minimum contour area to consider as a dot
min_contour_area = 800 # Adjust the threshold as needed

# Iterate over the contours
for contour in contours:
    # Calculate the area of the contour
    area = cv2.contourArea(contour)
    
    # Filter out contours with areas below the threshold
    if area > min_contour_area:
        # Draw the contour on the image
        cv2.drawContours(contour_img, [contour], -1, (0, 255, 0), 2)

# Plotting the images
fig, axs = plt.subplots(1, 2, figsize=(10, 5))

# Plot original image with contours
axs[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
axs[0].set_title("Original Image with Contours")
axs[0].axis('off')
axs[0].imshow(contour_img, alpha=0.5)

# Plot binary thresholded image
axs[1].imshow(inv_binary_thresh_img, cmap='gray')
axs[1].set_title("Binary Threshold")
axs[1].axis('off')

plt.tight_layout()
plt.show()
