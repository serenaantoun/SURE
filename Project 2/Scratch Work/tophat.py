"""
Problem: Background is changed to black, making the islands 
almost impossible to distinguish.
"""
import cv2
import numpy as np
from skimage import morphology
from skimage import io
from matplotlib import pyplot as plt

# Read the original image
image = io.imread("ACF.jpg")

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

# Apply white top-hat using scikit-image
selem = morphology.disk(20)  # Adjust the disk size as needed
white_tophat_img = morphology.white_tophat(inv_thresh_img, selem)

# Plotting the images
fig, axs = plt.subplots(1, 2, figsize=(15, 5))

axs[0].imshow(inv_thresh_img, cmap='gray')
axs[0].set_title("Inverse Binary Threshold")
axs[0].axis('off')

axs[1].imshow(white_tophat_img, cmap='gray')
axs[1].set_title("White Top-Hat")
axs[1].axis('off')

plt.tight_layout()
plt.show()
