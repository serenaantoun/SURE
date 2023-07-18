"""
Problem: Filter Not Strong Enough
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

# Apply Gaussian or median filtering to remove small dots
kernel_size = 15 # Adjust the kernel size as needed
filtered_img = cv2.GaussianBlur(inv_thresh_img, (kernel_size, kernel_size), 0)
# Or use median filtering instead
# filtered_img = cv2.medianBlur(inv_thresh_img, kernel_size)

# Plotting the images
fig, axs = plt.subplots(1, 2, figsize=(10, 5))

axs[0].imshow(inv_thresh_img, cmap='gray')
axs[0].set_title("Inverse Binary Threshold")
axs[0].axis('off')

axs[1].imshow(filtered_img, cmap='gray')
axs[1].set_title("Filtered Image")
axs[1].axis('off')

plt.tight_layout()
plt.show()
