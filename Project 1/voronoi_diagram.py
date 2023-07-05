import matplotlib.pyplot as plt  # Import the required libraries
import re  # Import the regular expression module
from scipy.spatial import Voronoi  # Import the Voronoi module from SciPy
import numpy as np  # Import the NumPy library

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = input()
coordinate_pattern = r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)"
matches = re.findall(coordinate_pattern, coordinate_input)  # Find all coordinate matches in the input
points = [[float(match[0]), float(match[2])] for match in matches]  # Convert the matched coordinates to floats and store them in a list

# Calculate the coordinates for the outside points
outside_points = [[0, 0],  # Top left corner
                  [0, height],  # Bottom left corner
                  [width, 0],  # Top right corner
                  [width, height],  # Bottom right corner
                  [width/2, 0],  # Midpoint on top edge
                  [width/2, height],  # Midpoint on bottom edge
                  [0, height/2],  # Midpoint on left edge
                  [width, height/2]]  # Midpoint on right edge

# Add the outside points to the list of coordinates
points.extend(outside_points)  # Extend the points list with the outside points

# Compute Voronoi diagram
vor = Voronoi(points)  # Perform Voronoi diagram computation on the points

# Define the scaling factor for creating smaller regions
scaling_factor = 0.10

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

# Plot the rectangle
ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')  # Plot the rectangle using its corner coordinates

# Plot the coordinated dots in black with smaller size
for i, point in enumerate(points[:-8]):  # Exclude the last 8 points (outside points)
    ax.plot(point[0], point[1], 'ko', markersize=2)  # Plot the coordinate dot as a black dot with size 2

# Plot the outside coordinates as black with smaller size
for point in points[-8:]:  # Plot only the last 8 points (outside points)
    ax.plot(point[0], point[1], 'ko', markersize=1)  # Plot the outside coordinate dot as a black dot with size 1

# Set the plot limits to include the entire rectangle
ax.set_xlim(0, width)  # Set the x-axis limits
ax.set_ylim(0, height)  # Set the y-axis limits

# Set the aspect ratio of the plot
ax.set_aspect('equal')  # Set the aspect ratio to equal

# Display the plot
plt.show()  # Show the plot













































