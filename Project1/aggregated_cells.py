"""
----------------------------------------------------------
Program: aggregated_cells.py
Researchers: Kennedy Keyes, Kurt Enriquez, Serena Antoun
Description: This file displays the aggregated Voronoi diagram for the gold's crack propagation model.
Users can choose cell sizes. Everything will be printed in files/images.

NOTE: The cells are not producing an offset within this program...
----------------------------------------------------------
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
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

# Calculate the polygons for each region/island
offset_polygons = []

for region in vor.regions:
    if region and -1 not in region:
        vertices = [vor.vertices[j] for j in region]
        polygon = Polygon(vertices)
        offset_polygons.append(polygon)

# Create larger cells
cell_size = int(input('Enter aggregated cell size: '))  # Ask user for cell size

grid_cells = []
for i in range(0, width, cell_size):
    for j in range(0, height, cell_size):
        grid_cells.append(box(i, j, i + cell_size, j + cell_size))

"""
# Dedicated space for automatic cell sizes (TESTING PURPOSES ONLY)
# Create larger cells
grid_cells = []
for i in range(0, width, 300):
    for j in range(0, height, 300):
        grid_cells.append(box(i, j, i + 300, j + 300))
"""

# Merge Voronoi cells within aggregated cells (merging the cells into one)
aggregated_cells = []
for grid_cell in grid_cells:
    merged_cells = [offset_polygon for offset_polygon in offset_polygons if offset_polygon.intersects(grid_cell)]
    if merged_cells:
        aggregated_cell = unary_union(merged_cells)
        aggregated_cells.append(aggregated_cell)

# Plot the Voronoi diagram with aggregated cells
fig, ax = plt.subplots()

for aggregated_cell in aggregated_cells:
    x, y = aggregated_cell.exterior.xy
    ax.fill(x, y, 'white', edgecolor='black')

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
ax.set_title("Aggregated Voronoi Diagram")

# Save the plot as an image
plt.savefig('aggregated_voronoi_diagram.png', dpi=300)

# Print the vertices of the aggregated cells to a text file
with open('aggregated_vertices.txt', 'w') as file:
    for i, cell in enumerate(aggregated_cells):
        file.write(f"Aggregated Cell {i+1}:\n")

        # check if the cell is a MultiPolygon
        if cell.geom_type == 'MultiPolygon':
            for polygon in cell:
                vertices = list(polygon.exterior.coords)[:-1]
                # Filter out negative vertices
                vertices = [(x, y) for x, y in vertices if x >= 0 and y >= 0]
                for j, vertex in enumerate(vertices):
                    x, y = vertex
                    vertex_label = f"Vertex {j + 1}"
                    file.write(f"{vertex_label}: {x}, {y}\n")
        else:
            vertices = list(cell.exterior.coords)[:-1]
            # Filter out negative vertices
            vertices = [(x, y) for x, y in vertices if x >= 0 and y >= 0]
            for j, vertex in enumerate(vertices):
                x, y = vertex
                vertex_label = f"Vertex {j + 1}"
                file.write(f"{vertex_label}: {x}, {y}\n")
        file.write('\n')

# Show the plot
plt.show()
