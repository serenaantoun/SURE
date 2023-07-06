import matplotlib.pyplot as plt
import re
from scipy.spatial import Voronoi
import numpy as np

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = input()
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

# Print the coordinates and vertices
print("Given Coordinates:")
for i, point in enumerate(points):
    print(f"Point {i + 1}: ({point[0]}, {point[1]})")

print("\nVoronoi Vertices:")
for i, vertex in enumerate(vor.vertices):
    print(f"Vertex {i + 1}: ({vertex[0]}, {vertex[1]})")

# Plot the Voronoi diagram with original regions
fig, ax = plt.subplots()  # Create a new plot
for region in vor.regions:  # Iterate over each region in the Voronoi diagram
    if region and -1 not in region:  # Exclude invalid regions and infinite regions
        polygon = [vor.vertices[i] for i in region]  # Get the vertices of the region
        polygon = np.array(polygon)  # Convert the polygon to a NumPy array
        # Plot the original Voronoi region with white lines and black outline
        ax.fill(polygon[:, 0], polygon[:, 1], 'white', edgecolor='black', linewidth=2)  # Fill the region with white color, set black outline with linewidth 0.5
        ax.plot(polygon[:, 0], polygon[:, 1], 'white', linewidth=1)  # Plot the region lines in white with linewidth 1

# Plot the rectangle and coordinates
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Plot the outside coordinates as white with smaller size and no border
for point in points[-24:]:
    ax.plot(point[0], point[1], 'wo', markersize=3, markeredgecolor='none')

# Plot the inner coordinates as black
for i, point in enumerate(points[:-24]):
    ax.plot(point[0], point[1], 'ko', markersize=1)

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')

ax.set_title("Crack Detection")  # Set the title of the plot

plt.show()




