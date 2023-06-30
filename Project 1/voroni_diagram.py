import matplotlib.pyplot as plt
import re
from scipy.spatial import Voronoi, voronoi_plot_2d
import numpy as np

# Get the dimensions of the rectangle from the user
width, height = map(float, input("Enter the width and height of the rectangle (separated by a space): ").split())

# Get the coordinates from the user
print("Enter the coordinates in the format '(x, y)', separated by commas:")
coordinate_input = input()
coordinate_pattern = r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)"
matches = re.findall(coordinate_pattern, coordinate_input)
points = [[float(match[0]), float(match[2])] for match in matches]

# Define the number of iterations for Lloyd's clustering algorithm
num_iterations = 1

# Define the scaling factor for creating smaller regions
scaling_factor = 0.10

for _ in range(num_iterations):
    # Compute Voronoi diagram
    vor = Voronoi(points)

    # Plot the Voronoi diagram with solid lines
    fig, ax = plt.subplots()
    voronoi_plot_2d(vor, ax=ax, show_points=False, show_vertices=False, line_colors='k')

    # Plot the rectangle
    plt.plot([0, 0, width, width, 0], [0, height, height, 0, 0], 'k-')

    # Plot the coordinated dots in black with smaller size
    for point in points:
        plt.plot(point[0], point[1], 'ko', markersize=2)

    # List to store the new points for the next iteration
    new_points = []

    # Iterate over Voronoi regions and create smaller regions inside
    for region in vor.regions:
        if region and -1 not in region:
            polygon = [vor.vertices[i] for i in region]
            polygon = np.array(polygon)
            centroid = np.mean(polygon, axis=0)
            smaller_polygon = polygon + (centroid - polygon) * scaling_factor  # Scale the polygon towards the centroid
            ax.fill(smaller_polygon[:, 0], smaller_polygon[:, 1], 'white', edgecolor='black')

            # Store the centroid as a new point for the next iteration
            new_points.append(centroid)

    # Update the points for the next iteration
    points = new_points

    # Set the plot limits to include the entire rectangle
    plt.xlim(0, width)
    plt.ylim(0, height)

# Display the plot after all iterations
plt.show()




























