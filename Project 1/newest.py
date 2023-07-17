import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Voronoi
from shapely.geometry import Polygon
from shapely.ops import polygonize

# Set the number of random points
num_points = 800

# Get the dimensions of the rectangle
width, height = 2000, 2000

# Generate unique random points
points = []
while len(points) < num_points:
    x, y = np.random.uniform(0, width), np.random.uniform(0, height)
    point = (x, y)
    if point not in points:
        points.append(point)

# Define the outside points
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
desired_distance = 800.0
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

# Plot the generated points
for point in points:
    ax.plot(point[0], point[1], 'bo', markersize=1)  # Blue dots for the generated points

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')
ax.set_title("Crack Detection")

plt.show()
