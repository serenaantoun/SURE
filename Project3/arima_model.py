import csv
import matplotlib.pyplot as plt

def read_data_from_csv(filename):
    data = {'x1': [], 'y1': [], 'x2': [], 'y2': []}
    with open(filename, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip the header row
        for row in reader:
            if len(row) >= 3:
                x_val = float(row[0])
                y_val_1 = float(row[1]) / 190.7386421
                y_val_2 = float(row[2]) / 408.2706342
                data['x1'].append(x_val)
                data['y1'].append(y_val_1)
                data['x2'].append(x_val)
                data['y2'].append(y_val_2)
    return data

def calculate_difference(data):
    diff_values = [y2 - y1 for y1, y2 in zip(data['y1'], data['y2'])]
    return diff_values

def plot_difference(data, diff_values):
    plt.plot(data['x1'], diff_values, color='green', label='Difference of Y Values', linewidth=2)
    plt.xlabel('X Values')
    plt.ylabel('Difference')
    plt.title('Difference between Actual and Target')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    filename = "/Users/antoun.serenaa/Desktop/SURE-Local/Project3/data.csv"
    data = read_data_from_csv(filename)

    print("Curve 1:")
    for i, val in enumerate(data['y1'], 1):
        print(f"X-Y Point {i}: {val:.4f}")

    print("\nCurve 2:")
    for i, val in enumerate(data['y2'], 1):
        print(f"X-Target Point {i}: {val:.4f}")

    diff_values = calculate_difference(data)
    plot_difference(data, diff_values)
