import matplotlib.pyplot as plt
import re
from scipy.spatial import Voronoi
import numpy as np

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Define the desired distance between the line and the smaller regions
desired_distance = 10.0

# Calculate the scaling factor based on the desired distance
scaling_factor = desired_distance / np.sqrt(width**2 + height**2)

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


# Plot the Voronoi diagram with smaller regions
fig, ax = plt.subplots()  # Create a new plot
for region in vor.regions:  # Iterate over each region in the Voronoi diagram
    if region and -1 not in region:  # Exclude invalid regions and infinite regions
        polygon = [vor.vertices[i] for i in region]  # Get the vertices of the region
        polygon = np.array(polygon)  # Convert the polygon to a NumPy array
        centroid = np.mean(polygon, axis=0)  # Compute the centroid of the polygon
        smaller_polygon = polygon + (centroid - polygon) * scaling_factor  # Scale the polygon towards the centroid
        # Plot the smaller Voronoi region
        ax.fill(smaller_polygon[:, 0], smaller_polygon[:, 1], 'white', edgecolor='black')  # Fill the region with white color and black edges

island_counter = 1
island_numbers = {}
smaller_polygons = []  # List to store the smaller polygons

for i, region in enumerate(vor.regions):
    if region and -1 not in region:
        if tuple(region) not in island_numbers:
            island_numbers[tuple(region)] = island_counter
            island_counter += 1
            polygon = [vor.vertices[j] for j in region]  # Get the vertices of the region
            polygon = np.array(polygon)  # Convert the polygon to a NumPy array
            centroid = np.mean(polygon, axis=0)  # Compute the centroid of the polygon
            smaller_polygon = polygon + (centroid - polygon) * scaling_factor  # Scale the polygon towards the centroid
            smaller_polygons.append(smaller_polygon)  # Store the smaller polygon

# Print the vertices for each island
print("Vertices for each island:")
for i, region in enumerate(island_numbers):
    island_index = island_numbers[region]
    print(f"Island {island_index}:")
    vertices = smaller_polygons[i]  # Use the smaller polygon vertices
    for vertex in vertices:
        print(vertex)
    print()

# Plot the rectangle
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Plot the given coordinate_input points
for point in points:
    ax.plot(point[0], point[1], 'bo', markersize=4)  # Blue circles for the given points

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')

# Set the smallest gap as the gap distance for all regions
ax.set_title("Crack Detection")
plt.show()
