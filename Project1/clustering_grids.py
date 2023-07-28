"""
----------------------------------------------------------
Program: clustering_grids.py
Researchers: Kennedy Keyes, Kurt Enriquez, Serena Antoun
Description: This file displays the grid clustering of the silver particles in the gold's dimension.
Users can choose targeted area size, offset, and to display labels or not. Everything will be printed in files/images.

NOTE: 0.10 is the biggest we can get the offset to currently be...
----------------------------------------------------------
"""

import matplotlib.pyplot as plt
import math
import re
import numpy as np

# Constant(s)
GRID_SIZE = 2000  # The total size of the gold's dimension (2000x2000 units)

"""
# Dedicated space for target area size and offset constants (TESTING PURPOSES ONLY)
TARGET_AREA_SIZE = 300
OFFSET = 0.1
"""

# Clustering silver particles into each area
def plot_border(ax, x, y, AREA_SIZE_X, AREA_SIZE_Y, OFFSET, labeled, area_number):
    border_x = [x + OFFSET, x + AREA_SIZE_X - OFFSET, x + AREA_SIZE_X - OFFSET, x + OFFSET, x + OFFSET]
    border_y = [y + OFFSET, y + OFFSET, y + AREA_SIZE_Y - OFFSET, y + AREA_SIZE_Y - OFFSET, y + OFFSET]
    ax.plot(border_x, border_y, color='r')
    if labeled:
        ax.text(x + AREA_SIZE_X / 2, y + AREA_SIZE_Y / 2, str(area_number), fontsize=12)

def main(coordinate_pairs, TARGET_AREA_SIZE, OFFSET):
    # Determine the minimum and maximum x and y values of the silver particles' coordinates
    min_x = min([x for x, y in coordinate_pairs])
    max_x = max([x for x, y in coordinate_pairs])
    min_y = min([y for x, y in coordinate_pairs])
    max_y = max([y for x, y in coordinate_pairs])

    # Calculate the number of areas needed in the gold's dimension
    num_areas_x = math.ceil(GRID_SIZE / TARGET_AREA_SIZE)
    num_areas_y = math.ceil(GRID_SIZE / TARGET_AREA_SIZE)

    # Calculate the actual size of the areas that fit within the dimension
    AREA_SIZE_X = GRID_SIZE / num_areas_x
    AREA_SIZE_Y = GRID_SIZE / num_areas_y

    fig, ax = plt.subplots()
    ax.set_xlim(0, GRID_SIZE)
    ax.set_ylim(0, GRID_SIZE)
    ax.set_aspect('equal', adjustable='box')
    ax.set_title("Clustering Silver Particles")

    # Ask the user if they want a labeled plot
    labeled = input("Would you like a labeled plot? (y/n): ").lower() == "y"

    # Prepare the file for saving the vertices/areas
    with open("clustering_vertices.txt", "w") as file:
        # Draw borders around each area and plot provided coordinates
        for i in range(num_areas_x):
            for j in range(num_areas_y):
                x = i * AREA_SIZE_X
                y = j * AREA_SIZE_Y
                area_number = i * num_areas_y + j + 1
                plot_border(ax, x, y, AREA_SIZE_X, AREA_SIZE_Y, OFFSET, labeled, area_number)

                # Write the vertices of the area to the file
                file.write(f"Area {area_number}:\n Vertex 1: {x + OFFSET}, {y + OFFSET}\n Vertex 2: {x + AREA_SIZE_X - OFFSET}, {y + OFFSET}\n "
                           f"Vertex 3: {x + AREA_SIZE_X - OFFSET}, {y + AREA_SIZE_Y - OFFSET}\n Vertex 4: {x + OFFSET}, {y + AREA_SIZE_Y - OFFSET}\n\n")

                # Loop through the provided coordinate pairs
                for pair in coordinate_pairs:
                    # Check if the coordinates are within the exact area without using OFFSET
                    if (
                        x <= pair[0] < x + AREA_SIZE_X and
                        y <= pair[1] < y + AREA_SIZE_Y
                    ):
                        plt.scatter(pair[0], pair[1], color='b', s=10)

    plt.savefig('clustering_grids.png')  # Save the plot as an image
    plt.show()

if __name__ == "__main__":
    TARGET_AREA_SIZE = int(input("Enter target area size: "))  # The desired size of each area
    OFFSET = float(input("Enter offset value: "))  # The equal spacing from each clustering grid

    # Define your coordinate pairs for the silver particles here
    coordinate_pairs_str = input("Enter coordinate pairs as '(x1, y1), (x2, y2), ...': ")
    points_str = re.findall(r"\((-?\d+(\.\d+)?), (-?\d+(\.\d+)?)\)", coordinate_pairs_str)
    coordinate_pairs = [(float(x), float(y)) for x, _, y, _ in points_str]

    """
    # Dedicated space for generating random silver particles (TESTING PURPOSES ONLY)
    num_points = 800
    coordinate_pairs = np.random.rand(num_points, 2) * [GRID_SIZE, GRID_SIZE]
    coordinate_pairs = list(set(tuple(p) for p in coordinate_pairs))[:num_points]
    """

    main(coordinate_pairs, TARGET_AREA_SIZE, OFFSET)
