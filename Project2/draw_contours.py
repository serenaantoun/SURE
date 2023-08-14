"""
This program reads in the ACF image and converts it to grayscale.
The gray scaled image has the inverse binary inverse threshold applied
and a contour is drawn with a minimium contour area as a constraint.
The constraint can be adjusted to omit the contour from drawing small islands.
"""
import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread("ACF.jpg")

# Convert the image to grayscale
gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply CLAHE (Contrast Limited Adaptive Histogram Equalization) for better contrast
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))  # increase clipLimit for more contrast
gray_img_clahe = clahe.apply(gray_img)

# Set threshold value and maximum pixel value. Higher th value = stronger contrast
th = 80  
max_val = 255  

# Explain parameters
_, inv_binary_thresh_img = cv2.threshold(gray_img_clahe, th, max_val, cv2.THRESH_BINARY_INV)

# Define the size of the structuring element for morphological opening
kernel_size = 19  # Adjust the kernel size as needed to control dot filtering, higher = more filtering

# Perform morphological opening on the binary inverse threshold image
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
opened_img = cv2.morphologyEx(inv_binary_thresh_img, cv2.MORPH_OPEN, kernel)

# Find contours in the opened image
contours, _ = cv2.findContours(opened_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Draw contours on the original ACF image
contour_img = image.copy()
cv2.drawContours(contour_img, contours, -1, (255, 0, 0), 2)

# Plotting the images
fig, axs = plt.subplots(1, 2, figsize=(10, 5))

# Plot the centroid points on the ACF image with contours
for i, contour in enumerate(contours):
    moments = cv2.moments(contour)
    cX = int(moments["m10"] / moments["m00"])
    cY = int(moments["m01"] / moments["m00"])
    cv2.circle(contour_img, (cX, cY), 10, (0, 0, 0), -1)

# Plot original ACF image with contours
axs[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
axs[0].set_title("Original ACF with Contours from Filtered Image")
axs[0].axis('off')
axs[0].imshow(contour_img, alpha=0.5)

# Plot opened image
axs[1].imshow(opened_img, cmap='gray')
axs[1].set_title("Filtered Image (Inverse Binary Threshold + Morphological Opening)")
axs[1].axis('off')

plt.tight_layout()
plt.show()







