import math 

def calculate_organic_shapes(coordinates, center_x):
    # center of the circle
    # Get user input
    center_x = float(input("Enter minimum x-coordinate for the circle: "))
    center_y = float(input("Enter maximum x-coordinate for the circle: "))

    # radius of the circle
    r = 3

    # automatic calculation of the step size to get all of the 
    # integer x, y coords around the circle
    factor = int(r / 10)

    if factor == 0:
        factor = 1
    else:
        factor *= 100

    step_size = 0.01 / factor

    #Generated vertices
    quad = set()
    count = 0
    half_pi = math.pi / 2

    while count < half_pi:
        quad.add((int(round(r * math.cos(count))), int(round(r * math.sin(count)))))
        count += step_size 

    coords = (
        list((x + center_x, y + center_y) for x, y in quad) + 
        list((-x + center_x, y + center_y) for x, y in quad) + 
        list((-x + center_x, -y + center_y) for x, y in quad) + 
        list((x + center_x, -y + center_y) for x, y in quad)
    )


