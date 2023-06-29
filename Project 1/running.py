import cv2
import numpy as np
from skimage import io

# Read image; add an additional hole; find contours with hierarchy
blob = io.imread('https://i.stack.imgur.com/Ga5Pe.png')
# cv2.circle(blob, (380, 120), 25, 0, cv2.FILLED)
contours, hier = cv2.findContours(blob, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# Define sufficient enough colors for blobs
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

# Get blob indices with respect to hierarchy
blob_idx = np.squeeze(np.where(hier[0, :, 3] == -1))

# Initialize blank BGR image with same size as input
img = np.zeros((blob.shape[0], blob.shape[1], 3), np.uint8)

# Iterate all blobs
k = 0
for b_idx in np.nditer(blob_idx):
    # Add outer contour of blob to list
    blob_cnts = [contours[b_idx]]

    # Add inner contours of blob to list, if present
    cnt_idx = np.squeeze(np.where(hier[0, :, 3] == b_idx))
    if cnt_idx.size > 0:
        blob_cnts.extend([contours[c_idx] for c_idx in np.nditer(cnt_idx)])

    # Draw contours on the blank image
    cv2.drawContours(img, blob_cnts, -1, colors[k], 2)
    k += 1

# Create a window
cv2.imshow("Blobs", img)
cv2.waitKey(0)
cv2.destroyAllWindows()