import numpy as np
from scipy.spatial import Voronoi, voronoi_plot_2d
import matplotlib.pyplot as plt
import re

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = input()
coordinate_pattern = r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)"
matches = re.findall(coordinate_pattern, coordinate_input)
data_points = np.array([[float(match[0]), float(match[2])] for match in matches])

# Calculate the coordinates for the outside points
outside_points = [
    [-6.5, -6.5],
    [-6.5, height + 6.5],
    [width + 6.5, -6.5],
    [width + 6.5, height + 6.5],
    [width / 2, -6.5],
    [width / 2, height + 6.5],
    [-6.5, height / 2],
    [width + 6.5, height / 2],
    [width / 4, -6.5],
    [width / 4, height + 6.5],
    [3 * width / 4, -6.5],
    [3 * width / 4, height + 6.5],
    [-6.5, height / 4],
    [width + 6.5, height / 4],
    [-6.5, 3 * height / 4],
    [width + 6.5, 3 * height / 4],
    [width / 8, -6.5],
    [width / 8, height + 6.5],
    [7 * width / 8, -6.5],
    [7 * width / 8, height + 6.5],
    [-6.5, height / 8],
    [width + 6.5, height / 8],
    [-6.5, 7 * height / 8],
    [width + 6.5, 7 * height / 8],
]

# Combine data points and outside points
combined_points = np.concatenate((data_points, outside_points))

# Compute the Voronoi diagram with combined points
vor_combined = Voronoi(combined_points)

# Plotting the data points and lines with smaller width and smaller dots
fig, ax = plt.subplots()
voronoi_plot_2d(vor_combined, ax=ax, show_vertices=False, line_colors='k', line_width=1)  # Adjust line_width here
ax.plot(data_points[:, 0], data_points[:, 1], 'ko', markersize=1, markeredgewidth=0)  # Adjust markersize and markeredgewidth here
ax.set_xlim(-10, width + 10)  # Adjust x-axis limits as needed
ax.set_ylim(-10, height + 10)  # Adjust y-axis limits as needed
ax.set_aspect('equal')

# Draw the rectangle border
# rect_x = [0, width, width, 0, 0]
# rect_y = [0, 0, height, height, 0]

# ax.plot(rect_x, rect_y, 'r-', linewidth=2)  # Adjust line style & color
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Remove blue outline and plot the outside coordinates as white with smaller size and no border
for line in ax.lines:
    line.set_color('black')

# Plot the outside coordinates as white with smaller size and no border
for point in combined_points[len(data_points):]:
    ax.plot(point[0], point[1], 'wo', markersize=3, markeredgewidth=0, markeredgecolor='white', color='white')

ax.set_xlim(0, width)
ax.set_ylim(0, height)
plt.show()
