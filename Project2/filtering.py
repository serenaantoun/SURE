"""
This program applies a grayscale to an ACF image. Then, an inverse binary threshold is applied.
To get rid of small dots and shading, a morphological opening filter was applied. The kernal size
can be adjusted to get rid of varying sized dots.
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

# Apply inverse binary thresholding to the grayscale image
_, inv_binary_thresh_img = cv2.threshold(gray_img_clahe, th, max_val, cv2.THRESH_BINARY_INV)

# Define the size of the structuring element for morphological opening
kernel_size = 19 # Adjust the kernel size as needed

# Perform morphological opening on the binary inverse threshold image
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
opened_img = cv2.morphologyEx(inv_binary_thresh_img, cv2.MORPH_OPEN, kernel)

# Plotting the images
fig, axs = plt.subplots(1, 3, figsize=(12, 4))

# Plot Binary Inverse Threshold image
axs[0].imshow(inv_binary_thresh_img, cmap='gray')
axs[0].set_title("Binary Inverse Threshold")
axs[0].axis('off')

# Plot Morphological Opening image
axs[1].imshow(opened_img, cmap='gray')
axs[1].set_title("Morphological Opening")
axs[1].axis('off')

# Plot original image
axs[2].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
axs[2].set_title("Original Image")
axs[2].axis('off')

plt.tight_layout()
plt.show()
