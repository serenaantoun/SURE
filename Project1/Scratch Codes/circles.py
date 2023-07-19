import math
import matplotlib.pyplot as plt

def calculate_organic_shapes(coordinates, min_x, min_y, max_x, max_y):
    num_dots = len(coordinates)
    shapes = []
    
    # Calculate the dimensions of the rectangle
    width = max_x - min_x
    height = max_y - min_y

    # Calculate the maximum possible size of the circles based on the number of dots
    max_radius = min(width, height) / (4 * math.ceil(math.sqrt(num_dots)))
    
    for i in range(num_dots):
        x = coordinates[i][0]
        y = coordinates[i][1]
        
        # Determine the radius of the circle based on the position of the dot within the rectangle
        radius = min(x - min_x, max_x - x, y - min_y, max_y - y)
        radius = min(radius, max_radius)
        
        shapes.append((x, y, radius))
    
    return shapes

def plot_organic_shapes(shapes, coordinates, min_x, min_y, max_x, max_y):
    for shape in shapes:
        x, y, radius = shape
        circle = plt.Circle((x, y), radius, color='b', fill=False)
        plt.gca().add_patch(circle)
    
    # Plot the dots
    x_values = [coord[0] for coord in coordinates]
    y_values = [coord[1] for coord in coordinates]
    plt.scatter(x_values, y_values, color='r')
    
    # Plot the main rectangle border
    rectangle = plt.Rectangle((min_x, min_y), max_x - min_x, max_y - min_y, color='k', fill=False)
    plt.gca().add_patch(rectangle)
    
    # Adjust the axis limits to include the shapes and some padding
    padding = 0.2
    plt.xlim(min_x - padding, max_x + padding)
    plt.ylim(min_y - padding, max_y + padding)
    
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

# Get user input for rectangle coordinates
min_x = min_y = 0 # this makes to be 0 
max_x = max_y = float(input("Enter the length of your axes (in units): "))

# Get user input for coordinates
coordinates = input("Enter the coordinates (x1 y1, x2 y2,...): ")
coordinates = [tuple(map(float, coord.split())) for coord in coordinates.split(',')]
### needs to be like (x1, y1) (x2, y2) or x1, y1 x1, y2

# Calculate and display the organic shapes
shapes = calculate_organic_shapes(coordinates, min_x, min_y, max_x, max_y)
plot_organic_shapes(shapes, coordinates, min_x, min_y, max_x, max_y)

    