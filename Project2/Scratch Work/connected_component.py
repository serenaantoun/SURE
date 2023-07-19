"""
Problem: Just red images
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

# Apply inverse thresholding to the grayscale image
_, inv_thresh_img = cv2.threshold(gray_img_clahe, th, max_val, cv2.THRESH_BINARY_INV)

# Perform connected components analysis
num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(inv_thresh_img, connectivity=8)

# Filter out small dots based on area
min_dot_area = 20  # Adjust the minimum dot area as needed
filtered_labels = np.zeros_like(labels)
for label in range(1, num_labels):
    if stats[label, cv2.CC_STAT_AREA] > min_dot_area:
        filtered_labels[labels == label] = 255

# Get the coordinate points of the remaining dots
dot_coords = np.argwhere(filtered_labels == 255)

# Plotting the images
fig, axs = plt.subplots(1, 2, figsize=(10, 5))

axs[0].imshow(inv_thresh_img, cmap='gray')
axs[0].set_title("Inverse Binary Threshold")
axs[0].axis('off')

axs[1].imshow(filtered_labels, cmap='gray')
axs[1].set_title("Connected Compononets Algorithim")
axs[1].plot(dot_coords[:, 1], dot_coords[:, 0], 'r.', markersize=1)
axs[1].axis('off')

plt.tight_layout()
plt.show()
