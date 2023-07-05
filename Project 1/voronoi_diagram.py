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

# Define the scaling factor for creating smaller regions
scaling_factor = 0.10

# Find the smallest gap distance
smallest_gap = float("inf")  # Initialize with infinity

for region in vor.regions:
    if region and -1 not in region:
        polygon = [vor.vertices[i] for i in region]
        polygon = np.array(polygon)
        centroid = np.mean(polygon, axis=0)
        smaller_polygon = polygon + (centroid - polygon) * scaling_factor

        # Compute the minimum distance between vertices in the smaller polygon
        distances = np.linalg.norm(smaller_polygon - np.roll(smaller_polygon, 1, axis=0), axis=1)
        min_distance = np.min(distances)

        # Update the smallest gap if the current region has a smaller gap
        if min_distance < smallest_gap:
            smallest_gap = min_distance

# Plot the Voronoi diagram with smaller regions
fig, ax = plt.subplots()  # Create a new plot
for region in vor.regions:  # Iterate over each region in the Voronoi diagram
    if region and -1 not in region:  # Exclude invalid regions and infinite regions
        polygon = [vor.vertices[i] for i in region]  # Get the vertices of the region
        # print (polygon) // correct offset 
        polygon = np.array(polygon)  # Convert the polygon to a NumPy array
        centroid = np.mean(polygon, axis=0)  # Compute the centroid of the polygon
        smaller_polygon = polygon + (centroid - polygon) * scaling_factor  # Scale the polygon towards the centroid
        # Plot the smaller Voronoi region
        ax.fill(smaller_polygon[:, 0], smaller_polygon[:, 1], 'white', edgecolor='black')  # Fill the region with white color and black edges

# Plot the rectangle and coordinates
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

# Plot the outside coordinates as white with smaller size and no border
for point in points[-24:]:
    ax.plot(point[0], point[1], 'wo', markersize=3, markeredgecolor='none')

# Plot the inner coordinates as black
for i, point in enumerate(points[:-24]):
    ax.plot(point[0], point[1], 'ko', markersize=2)

ax.set_xlim(0, width)
ax.set_ylim(0, height)
ax.set_aspect('equal')

# Set the smallest gap as the gap distance for all regions
ax.set_title(f"Smallest Gap Distance: {smallest_gap}")
plt.show()













































