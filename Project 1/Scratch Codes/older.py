"""
This version is the most "recent success version"
"""

import matplotlib.pyplot as plt
import re
from scipy.spatial import Voronoi
import numpy as np
from shapely.geometry import Polygon

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Define the desired distance between the line and the smaller regions
desired_distance = 10.0

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = "(10, 20), (30, 40), (50, 60), (25, 70), (40, 10), (55, 30)"
coordinate_pattern = r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)"
matches = re.findall(coordinate_pattern, coordinate_input)
points = [[float(match[0]), float(match[2])] for match in matches]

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
]

points.extend(outside_points)

# Compute Voronoi diagram
vor = Voronoi(points)

# Calculate the scaling factor based on the desired distance
scaling_factor = desired_distance / np.sqrt(width ** 2 + height ** 2)

# Calculate the offset polygons for each island
offset_polygons = []

for region in vor.regions:
    if region and -1 not in region:
        vertices = [vor.vertices[j] for j in region]
        polygon = Polygon(vertices)
        offset_polygon = polygon.buffer(-scaling_factor, join_style=2)
        offset_polygons.append(offset_polygon)

# Plot the Voronoi diagram with smaller regions
fig, ax = plt.subplots()

for offset_polygon in offset_polygons:
    x, y = offset_polygon.exterior.xy
    ax.fill(x, y, 'white', edgecolor='black')

# Print the island and its vertices
print("Vertices for each island:")
for i, offset_polygon in enumerate(offset_polygons):
    island_index = i + 1
    print(f"Island {island_index}:")
    vertices = list(offset_polygon.exterior.coords)[:-1]  # Exclude the last duplicate vertex
    for j, vertex in enumerate(vertices):
        x, y = vertex
        print(f"Vertex {j + 1}: {x}, {y}")
    print()


# Plot the rectangle
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Plot the given coordinate_input points
for point in points:
    ax.plot(point[0], point[1], 'bo', markersize=4)  # Blue circles for the given points

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')
ax.set_title("Crack Detection")

plt.show()
