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
    
    # Adjust the positions to prevent collision
    for i in range(num_dots):
        x1, y1, r1 = shapes[i]
        for j in range(i+1, num_dots):
            x2, y2, r2 = shapes[j]
            distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            min_distance = r1 + r2
            
            if distance < min_distance:
                # Calculate the new positions based on the desired distance between circles
                ratio = min_distance / distance
                x1_new = x1 + (x2 - x1) * (ratio - 1) / 2
                y1_new = y1 + (y2 - y1) * (ratio - 1) / 2
                x2_new = x2 - (x2 - x1) * (ratio - 1) / 2
                y2_new = y2 - (y2 - y1) * (ratio - 1) / 2
                
                shapes[i] = (x1_new, y1_new, r1)
                shapes[j] = (x2_new, y2_new, r2)
    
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



