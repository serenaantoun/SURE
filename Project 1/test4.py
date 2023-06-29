import math
import matplotlib.pyplot as plt

def calculate_organic_shapes(coordinates, min_x, min_y, max_x, max_y):
    num_dots = len(coordinates)
    shapes = []
    
    # Calculate the dimensions of the rectangle
    width = max_x - min_x
    height = max_y - min_y
    
    # Calculate the maximum possible size of the rectangles based on the number of dots
    max_size_x = width / (2 * math.ceil(math.sqrt(num_dots)))
    max_size_y = height / (2 * math.ceil(math.sqrt(num_dots)))
    
    for i in range(num_dots):
        x = coordinates[i][0]
        y = coordinates[i][1]
        
        # Determine the size of the rectangle based on the position of the dot within the rectangle
        size_x = x - min_x if x < max_x - x else max_x - x
        size_y = y - min_y if y < max_y - y else max_y - y
        
        # Adjust the size of the rectangle if it exceeds the maximum possible size
        size_x = min(size_x, max_size_x)
        size_y = min(size_y, max_size_y)
        
        shapes.append((x, y, size_x, size_y))
    
    return shapes

def plot_organic_shapes(shapes, coordinates, min_x, min_y, max_x, max_y):
    for shape in shapes:
        x, y, size_x, size_y = shape
        rectangle = plt.Rectangle((x - size_x, y - size_y), size_x * 2, size_y * 2, color='b', fill=False)
        plt.gca().add_patch(rectangle)
    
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
min_x = float(input("Enter minimum x-coordinate for the rectangle: "))
max_x = float(input("Enter maximum x-coordinate for the rectangle: "))
min_y = float(input("Enter minimum y-coordinate for the rectangle: "))
max_y = float(input("Enter maximum y-coordinate for the rectangle: "))

# Get user input for coordinates
coordinates = []
for i in range(4):
    x = float(input(f"Enter x-coordinate for dot {i+1}: "))
    y = float(input(f"Enter y-coordinate for dot {i+1}: "))
    coordinates.append((x, y))

# Calculate and display the organic shapes
shapes = calculate_organic_shapes(coordinates, min_x, min_y, max_x, max_y)
plot_organic_shapes(shapes, coordinates, min_x, min_y, max_x, max_y)





