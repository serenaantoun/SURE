import matplotlib.pyplot as plt
import re
from scipy.spatial import Voronoi
import numpy as np

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = "(10, 20), (30, 40), (50, 60), (25, 70), (40, 10), (55, 30), (5, 50), (15, 65), (35, 5), (45, 45), (50, 75), (12, 23), (34, 56), (16, 30), (50, 30), (20, 40), (30, 10), (40, 20), (10, 60), (15, 25), (50, 50), (12, 50), (35, 15), (18, 48), (52, 36), (24, 62), (55, 13), (11, 47), (33, 53), (27, 40), (50, 20), (35, 70), (48, 10), (22, 30), (40, 45), (30, 30), (58, 60), (5, 10), (10, 50), (25, 35), (37, 60), (15, 75), (32, 50), (45, 5), (20, 30), (28, 28), (39, 39), (49, 49), (23, 59), (30, 20), (35, 45), (55, 10), (13, 60), (20, 30), (24, 40), (10, 10), (25, 25), (35, 35), (34, 60), (10, 70), (18, 10), (20, 60), (39, 60), (29, 10), (55, 55), (20, 40), (35, 70), (45, 10), (12, 40), (15, 15), (30, 60), (49, 10), (51, 60), (15, 10), (30, 50), (20, 40), (35, 70), (45, 10), (46, 40), (40, 40), (58, 75), (52, 70), (42, 55), (38, 45), (53, 20), (28, 50), (59, 32), (21, 37), (31, 20), (17, 28), (57, 40), (50, 60), (26, 35), (23, 45), (47, 58), (56, 22), (13, 38), (32, 50), (25, 29), (44, 48), (41, 52), (14, 56), (19, 47), (51, 60), (18, 31), (27, 43), (29, 34), (54, 15), (36, 50), (49, 22), (20, 54), (55, 30), (24, 39), (43, 49), (45, 25), (16, 45), (33, 29), (30, 19), (37, 53), (46, 35), (39, 23), (22, 45), (48, 29), (34, 37), (55, 50), (12, 47), (40, 19), (50, 35), (35, 30), (11, 35), (47, 40), (26, 20), (15, 20), (21, 53), (56, 60), (53, 45), (42, 58), (25, 18), (49, 37), (20, 26), (31, 39), (30, 25), (23, 32), (27, 28), (19, 59), (17, 52), (58, 28), (22, 51), (16, 58), (37, 25), (32, 37), (24, 20), (13, 28), (40, 32), (28, 15), (50, 43), (39, 47), (46, 52), (55, 47), (33, 22), (15, 42), (35, 58), (45, 29), (18, 20), (29, 46), (11, 51), (2, 5), (2, 22), (2, 40), (2, 60), (2, 75), (2, 30), (12, 3), (6, 3), (18, 3), (25, 3), (45, 2), (51, 3), (58, 3), (59, 20), (1, 16), (3, 68), (10, 76), (28, 76), (34, 76), (45, 75), (58, 68), (30, 3)"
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
    [width / 8, -6.5],             
    [width / 8, height + 6.5],     
    [7 * width / 8, -6.5],          
    [7 * width / 8, height + 6.5],  
    [-6.5, height / 8],             
    [width + 6.5, height / 8],      
    [-6.5, 7 * height / 8],         
    [width + 6.5, 7 * height / 8],
]

points.extend(outside_points)

# Compute Voronoi diagram
vor = Voronoi(points)

# Get the finite regions (excluding invalid and infinite regions)
finite_regions = [region for region in vor.regions if -1 not in region and len(region) > 0]

# Create a dictionary to store the island index as the key and the associated vertices as the value
islands = {}

# Iterate over each finite region
for i, region in enumerate(finite_regions):
    # Skip the regions with only one vertex (unbounded regions)
    if len(region) > 1:
        # Store the vertices of the current island in the dictionary
        islands[i] = [vor.vertices[vertex_index] for vertex_index in region]

# Calculate the duplicated regions
duplicated_regions = []
scale_factor = 0.7  # Adjust the scale factor to control the size of the duplicated regions
distance_factor = 0.3  # Adjust the distance factor to control the distance between original and duplicated regions

for region in finite_regions:
    if len(region) > 1:
        vertices = [vor.vertices[vertex_index] for vertex_index in region]
        centroid = np.mean(vertices, axis=0)  # Calculate the centroid of the original region
        
        duplicated_vertices = []
        for vertex in vertices:
            displacement = vertex - centroid  # Calculate the displacement vector from centroid to vertex
            scaled_displacement = displacement * scale_factor  # Scale down the displacement vector
            duplicated_vertex = centroid + scaled_displacement  # Add scaled displacement to centroid
            duplicated_vertices.append(duplicated_vertex)
        
        duplicated_regions.append(duplicated_vertices)

# Print the vertices grouped by islands
print("Vertices Grouped by Islands:")
for island_index, vertices in islands.items():
    print(f"Island {island_index + 1}:")
    for vertex_index, vertex in enumerate(vertices):
        print(f"Vertex {vertex_index + 1}: ({vertex[0]}, {vertex[1]})")
    print()

# Plot the Voronoi diagram with original and duplicated regions
fig, ax = plt.subplots()  # Create a new plot
for region in vor.regions:  # Iterate over each region in the Voronoi diagram
    if region and -1 not in region:  # Exclude invalid regions and infinite regions
        polygon = [vor.vertices[i] for i in region]  # Get the vertices of the region
        polygon = np.array(polygon)  # Convert the polygon to a NumPy array
        # Plot the original Voronoi region with white lines and black outline
        ax.fill(polygon[:, 0], polygon[:, 1], 'white', edgecolor='black', linewidth=1)  # Fill the region with white color, set black outline with linewidth 0.5

# Plot the duplicated regions with red lines
for region in duplicated_regions:
    polygon = np.array(region)
    ax.fill(polygon[:, 0], polygon[:, 1], 'white', edgecolor='red', linewidth=1, alpha=0.5)

# Plot the rectangle and coordinates
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Plot the outside coordinates as white with smaller size and no border
for point in points[-24:]:
    ax.plot(point[0], point[1], 'wo', markersize=1, markeredgecolor='none')

# Plot the inner coordinates as black
for i, point in enumerate(points[:-24]):
    ax.plot(point[0], point[1], 'ko', markersize=1)

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')

ax.set_title("Crack Detection")  # Set the title of the plot

plt.show()