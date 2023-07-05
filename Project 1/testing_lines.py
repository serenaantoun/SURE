import numpy as np
from scipy.spatial import Voronoi, voronoi_plot_2d
import matplotlib.pyplot as plt

# Generate example data points
#data_points = np.array([[1, 2], [2, 4], [3, 2], [4, 4], [5, 1], [6, 3], [7, 2]])
data_points = np.array([
    [10, 20], [30, 40], [50, 60], [25, 70], [40, 10], [55, 30], [5, 50], [15, 65],

])

# Compute the Voronoi diagram
vor = Voronoi(data_points)

# Print out Verticies
print("Voronoi Vertices:")
for vertex in vor.vertices:
    x, y = vertex
    if x > 0 and y > 0:
        print(f"x: {x}, y: {y}")

# Separate each data point into its own group
groups = []
for region in vor.regions:
    group = [v for v in region if v >= 0]
    if len(group) > 0:
        groups.append(group)

# Get the bounding box of the Voronoi diagram
min_x = np.min(data_points[:, 0]) - 1
max_x = np.max(data_points[:, 0]) + 1
min_y = np.min(data_points[:, 1]) - 1
max_y = np.max(data_points[:, 1]) + 1

# Plotting the data points and lines with thicker width
fig, ax = plt.subplots()
voronoi_plot_2d(vor, ax=ax, show_vertices=False, line_colors='k', line_width=2)
ax.plot(data_points[:, 0], data_points[:, 1], 'ko')
ax.set_xlim(min_x, max_x)
ax.set_ylim(min_y, max_y)
plt.show()
