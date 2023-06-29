import cv2
import numpy as np
from skimage import io

# Read image; add an additional hole; find contours with hierarchy
blob = io.imread('https://i.stack.imgur.com/Ga5Pe.png')
# cv2.circle(blob, (380, 120), 25, 0, cv2.FILLED)
contours, hier = cv2.findContours(blob, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE+2)

# Define sufficient enough colors for blobs
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

# Get blob indices with respect to hierarchy
blob_idx = np.squeeze(np.where(hier[0, :, 3] == -1))

# Prompt user for the number of blobs
#num_blobs = int(input("Enter the number of blobs: "))

# Limit the number of blobs based on user input
#if num_blobs > len(blob_idx):
 #   num_blobs = len(blob_idx)
blob_imgs = []

# Initialize blank BGR image with same size as input
img = np.zeros((blob.shape[0], blob.shape[1], 3), np.uint8)

# Iterate over a subset of blobs based on the user input
for i in range(len(blob_imgs)):
    # Add outer contour of blob to list
    b_idx = blob_idx[i]
    blob_cnts = [contours[b_idx]]

    # Draw contours on the blank image
    cv2.drawContours(img, blob_cnts, -1, colors[i], 2)

# Create a window
cv2.imshow("Blobs", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
