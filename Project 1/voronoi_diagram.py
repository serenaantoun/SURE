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
outside_points = [[0, 0],
                  [0, height],
                  [width, 0],
                  [width, height],
                  [width/2, 0],
                  [width/2, height],
                  [0, height/2],
                  [width, height/2]]

# Add the outside points to the list of coordinates
points.extend(outside_points)

# Define the number of iterations for Lloyd's clustering algorithm
num_iterations = 1

# Define the scaling factor for creating smaller regions
scaling_factor = 0.10

for _ in range(num_iterations):
    # Compute Voronoi diagram
    vor = Voronoi(points)

    # Plot the Voronoi diagram with smaller regions
    fig, ax = plt.subplots()
    for region in vor.regions:
        if region and -1 not in region:
            polygon = [vor.vertices[i] for i in region]
            polygon = np.array(polygon)
            centroid = np.mean(polygon, axis=0)
            smaller_polygon = polygon + (centroid - polygon) * scaling_factor  # Scale the polygon towards the centroid

            # Plot the smaller Voronoi region
            ax.fill(smaller_polygon[:, 0], smaller_polygon[:, 1], 'white', edgecolor='black')

    # Plot the rectangle
    ax.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

    # Plot the coordinated dots in black with smaller size
    for i, point in enumerate(points[:-8]):  # Exclude the last 8 points
        ax.plot(point[0], point[1], 'ko', markersize=2)
    
    # Plot the outside coordinates as black with smaller size
    for point in points[-8:]:  # Plot only the last 8 points
        ax.plot(point[0], point[1], 'ko', markersize=1)

    # Set the plot limits to include the entire rectangle
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)

    # Set the aspect ratio of the plot
    ax.set_aspect('equal')

    # Display the plot for each iteration
    plt.show()












































