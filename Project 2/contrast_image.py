from skimage import io # io allows reading images
from matplotlib import pyplot as plt

image = io.imread("ACF.jpg", as_gray=True)
plt.imshow(image)

