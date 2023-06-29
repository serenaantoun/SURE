import numpy as np
from scipy.spatial import Voronoi, voronoi_plot_2d
import matplotlib.pyplot as plt

# Generate example data points
data_points = np.array([[1, 2], [2, 4], [3, 2], [4, 4], [5, 1], [6, 3], [7, 2]])

# Compute the Voronoi diagram
vor = Voronoi(data_points)

# Separate each data point into its own group
groups = []
for region in vor.regions:
    group = [v for v in region if v >= 0]
    if len(group) > 0:
        groups.append(group)

# Plotting the data points and lines
fig, ax = plt.subplots()
voronoi_plot_2d(vor, ax=ax, show_vertices=False, line_colors='blue')
ax.plot(data_points[:, 0], data_points[:, 1], 'ko')
plt.axis('equal')
plt.show()
