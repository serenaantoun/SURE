import numpy as np
from scipy.spatial import Voronoi, voronoi_plot_2d
import matplotlib.pyplot as plt
import re

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = "(10, 20), (30, 40), (50, 60), (25, 70), (40, 10), (55, 30), (5, 50), (15, 65), (35, 5), (45, 45), (50, 75), (12, 23), (34, 56), (40, 45), (16, 30), (50, 30), (20, 40), (55, 55), (30, 10), (40, 20), (10, 60), (15, 25), (50, 50), (12, 50), (35, 15), (18, 48), (52, 36), (24, 62), (55, 13), (11, 47), (33, 53), (27, 40), (50, 20), (35, 70), (48, 10), (22, 30), (40, 45), (30, 30), (58, 60), (5, 10), (10, 50), (25, 35), (37, 60), (15, 75), (32, 50), (45, 5), (20, 30), (28, 28), (39, 39), (49, 49), (23, 59), (30, 20), (35, 45), (55, 10), (13, 60), (20, 30), (24, 40), (25, 25), (50, 50), (10, 10), (30, 30), (50, 50), (25, 25), (40, 40), (55, 55), (15, 15), (35, 35), (50, 50), (34, 60), (10, 70), (30, 50), (50, 30), (18, 10), (20, 60), (15, 25), (39, 60), (29, 10), (50, 30), (30, 50), (10, 70), (25, 25), (35, 35), (55, 55), (20, 40), (10, 10), (30, 30), (50, 50), (35, 70), (45, 10), (12, 40), (25, 25), (40, 40), (55, 55), (15, 15), (35, 35), (50, 50), (30, 60), (10, 70), (30, 50), (50, 30), (49, 10), (20, 60), (15, 25), (51, 60), (15, 10), (50, 30), (30, 50), (10, 70), (25, 25), (35, 35), (55, 55), (20, 40), (10, 10), (30, 30), (50, 50), (35, 70), (45, 10), (46, 40), (25, 25), (40, 40), (55, 55), (15, 15) (58, 75), (52, 70), (42, 55), (38, 45), (53, 20), (28, 50), (59, 32), (21, 37), (31, 20), (17, 28), (57, 40), (50, 60), (26, 35), (23, 45), (47, 58), (56, 22), (13, 38), (32, 50), (25, 29), (44, 48), (41, 52), (14, 56), (19, 47), (51, 60), (18, 31), (27, 43), (29, 34), (54, 15), (36, 50), (49, 22), (20, 54), (55, 30), (24, 39), (43, 49), (45, 25), (16, 45), (33, 29), (30, 19), (37, 53), (46, 35), (39, 23), (22, 45), (48, 29), (34, 37), (55, 50), (12, 47), (40, 19), (50, 35), (35, 30), (11, 35), (47, 40), (26, 20), (15, 20), (21, 53), (56, 60), (53, 45), (42, 58), (25, 18), (49, 37), (20, 26), (31, 39), (30, 25), (23, 32), (27, 28), (19, 59), (17, 52), (58, 28), (22, 51), (16, 58), (37, 25), (32, 37), (24, 20), (13, 28), (40, 32), (28, 15), (50, 43), (39, 47), (46, 52), (55, 47), (33, 22), (15, 42), (35, 58), (45, 29), (18, 20), (29, 46), (11, 51), (2, 5), (2, 22), (2, 40), (2, 60), (2, 75), (2, 30), (12, 3), (6, 3), (18, 3), (25, 3), (45, 2), (51, 3), (58, 3), (59, 20), (1, 16), (3, 68), (10, 76), (28, 76), (34, 76), (45, 75), (58, 68), (30, 3)"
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

# Set the number of gridlines along the x and y-axis
gridlines_x = 5
gridlines_y = 5

# Calculate the step size for each gridline
step_x = step_y = width / gridlines_x

# Create the major and minor gridlines
ax.set_xticks(np.arange(0, width + step_x, step_x), minor=False)
ax.set_yticks(np.arange(0, height + step_y, step_y), minor=False)
#ax.set_xticks(np.arange(-5, width + 5, step_x), minor=True)
#ax.set_yticks(np.arange(-5, height + 5, step_y), minor=True)

# Show the gridlines
ax.grid(which='minor', color='red', linestyle='-', linewidth=0.5)
ax.grid(which='major', color='red', linestyle='-', linewidth=1)

ax.set_xlim(-10, width + 10)  # Adjust x-axis limits as needed
ax.set_ylim(-10, height + 10)  # Adjust y-axis limits as needed
ax.set_aspect('equal')

ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Remove blue outline and plot the outside coordinates as white with smaller size and no border
for line in ax.lines:
    line.set_color('black')

# Plot the outside coordinates as white with smaller size and no border
for point in combined_points[len(data_points):]:
    ax.plot(point[0], point[1], 'wo', markersize=3, markeredgewidth=0, markeredgecolor='white', color='white')


regions = vor_combined.regions
for i, region in enumerate(regions):
    if region and -1 not in region:
        print("Island", i)
        for j, vertex_index in enumerate(region):
            vertex = vor_combined.vertices[vertex_index]
            print(f"vertex {j + 1}: {vertex[0]}, {vertex[1]}")
            
ax.set_xlim(0, width)
ax.set_ylim(0, height)
plt.show()
