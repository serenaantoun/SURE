"""
Problem: Filtering not strong enough. 2nd close candidate.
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
_, binary_thresh_img = cv2.threshold(gray_img_clahe, th, max_val, cv2.THRESH_BINARY)

# Perform adaptive thresholding, change C value and blockSize to adjust filtering
adaptive_thresh_img = cv2.adaptiveThreshold(binary_thresh_img, max_val, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, blockSize=51, C=5)

# Apply morphological opening to remove small dots
kernel_size = 3  # Adjust the kernel size as needed
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
opened_img = cv2.morphologyEx(adaptive_thresh_img, cv2.MORPH_OPEN, kernel)

# Plotting the images
fig, axs = plt.subplots(1, 3, figsize=(12, 4))

axs[0].imshow(gray_img_clahe, cmap='gray')
axs[0].set_title("Grayscale Image with CLAHE")
axs[0].axis('off')

axs[1].imshow(binary_thresh_img, cmap='gray')
axs[1].set_title("Binary Threshold")
axs[1].axis('off')

axs[2].imshow(opened_img, cmap='gray')
axs[2].set_title("Morphological Opening + Adaptive")
axs[2].axis('off')

plt.tight_layout()
plt.show()
