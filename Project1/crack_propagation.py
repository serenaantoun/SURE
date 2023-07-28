"""
----------------------------------------------------------
Program: crack_propagation.py
Researchers: Kennedy Keyes Kurt Enriquez, Serena Antoun
Description: This file displays the original Voronoi diagram for the gold's crack propagation model.
Users can label the islands/vertices and output an offset if wanted. Everything will be printed in files/images.

NOTE: Finished.
----------------------------------------------------------
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Polygon
from shapely.ops import polygonize
import re

# Setting the gold's dimension
width, height = 2000, 2000

# Prompt the user to enter the coordinated points for the silver particles
points_input = input("Enter the coordinated points in the format of (x, y), (x, y), ...: ")

# Extract the coordinates from the input string above
points_str = re.findall(r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)", points_input)
points = [(float(x), float(y)) for x, _, y, _ in points_str]

"""
# Dedicated space for generating random silver particles (TESTING PURPOSES ONLY)
num_points = 800
points = np.random.rand(num_points, 2) * [width, height]
points = list(set(tuple(p) for p in points))[:num_points]
"""

# Define the "outside points" (these coordinates surround the gold's exterior border, eliminating the appearance of Voronoi infinite lines)
outside_points = [
    [-100.5, -100.5],
    [-100.5, height + 100.5],
    [width + 100.5, -100.5],
    [width + 100.5, height + 100.5],
    [width / 2, -100.5],
    [width / 2, height + 100.5],
    [-100.5, height / 2],
    [width + 100.5, height / 2],
    [width / 4, -100.5],
    [width / 4, height + 100.5],
    [3 * width / 4, -100.5],
    [3 * width / 4, height + 100.5],
    [-100.5, height / 4],
    [width + 100.5, height / 4],
    [-100.5, 3 * height / 4],
    [width + 100.5, 3 * height / 4],
]

points.extend(outside_points)

# Compute the Voronoi diagram (representation of the gold breaking with each silver particle in their own gold region/island)
vor = Voronoi(points)

# Prompt the user to enter the offset value (the spacing between each gold region/island)
offset = float(input("Enter the offset value for the gold regions: "))

# Calculate the polygons for each region/island
offset_polygons = []

for region in vor.regions:
    if region and -1 not in region:
        vertices = [vor.vertices[j] for j in region]
        polygon = Polygon(vertices)
        offset_polygon = polygon.buffer(-offset, join_style=2)
        offset_polygons.append(offset_polygon)

# Create a dictionary to store the island labels
island_labels = {}

# Prompt the user to decide if labels should appear or not on the Voronoi Diagram (labels of vertices for each island)
label_choice = input("Do you want labels to appear on the diagram? (Y/N): ")

# Plot the Voronoi diagram with "smaller" regions (the offset sizing occurs here)
fig, ax = plt.subplots()

for i, offset_polygon in enumerate(offset_polygons):
    x, y = offset_polygon.exterior.xy
    ax.fill(x, y, 'white', edgecolor='black')

    # Get the centroid of the island
    centroid = offset_polygon.centroid

    # Skip islands with invalid centroids or empty points (this is if your offset value is too large for the coordinates)
    if centroid.is_valid and not centroid.is_empty:
        centroid_x, centroid_y = centroid.x, centroid.y

        # Label the island if it is within the boundaries and user chose 'Y' (labels will only appear inside of the grid when viewing)
        if 0 <= centroid_x <= width and 0 <= centroid_y <= height and label_choice.upper() == 'Y':
            island_index = i + 1
            island_label = f"{island_index}"
            ax.text(centroid_x, centroid_y, island_label, color='blue', ha='center', va='center', fontsize=6,
                    clip_on=True)

            # Store the island label in the dictionary
            island_labels[island_index] = (centroid_x, centroid_y)

        # Label the vertices if user chose 'Y' (labels will only appear inside of the grid when viewing)
        if label_choice.upper() == 'Y':
            vertices = list(offset_polygon.exterior.coords)[:-1]
            for j, vertex in enumerate(vertices):
                vertex_x, vertex_y = vertex
                # Display the vertex label if it is within the boundaries
                if 0 <= vertex_x <= width and 0 <= vertex_y <= height:
                    vertex_label = f"V{j + 1}"
                    ax.text(vertex_x, vertex_y, vertex_label, color='red', ha='center', va='center', fontsize=5.5,
                            clip_on=True)

# Plot the dimension's outline
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Visibly display the coordinated points for the silver particles only (color is blue)
for point in points:
    if point in outside_points:
        ax.plot(point[0], point[1], 'wo', markersize=1)
    else:
        ax.plot(point[0], point[1], 'bo', markersize=1)

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')
ax.set_title("Crack Propagation Model")

# Save the plot as an image
plt.savefig('crack_propagation_model.png', dpi=300)

# Print the island and its vertices with labels to a text file
with open('crack_propagation_vertices.txt', 'w') as file:
    file.write("Vertices for each island:\n")
    for i, offset_polygon in enumerate(offset_polygons):
        island_index = i + 1
        file.write(f"Island {island_index}:\n")
        vertices = list(offset_polygon.exterior.coords)[:-1]
        # Filter out negative vertices
        vertices = [(x, y) for x, y in vertices if x >= 0 and y >= 0]
        for j, vertex in enumerate(vertices):
            x, y = vertex
            vertex_label = f"Vertex {j + 1}"
            file.write(f"{vertex_label}: {x}, {y}\n")
        file.write('\n')

# Show the plot
plt.show()