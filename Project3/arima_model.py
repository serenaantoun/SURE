import csv
import matplotlib.pyplot as plt

def read_data_from_csv(filename):
    data = {'x1': [], 'y1': [], 'x2': [], 'y2': []}
    with open(filename, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip the header row
        for row in reader:
            if len(row) >= 3:
                data['x1'].append(float(row[0]))
                data['y1'].append(float(row[1]))
                data['x2'].append(float(row[0]))
                data['y2'].append(float(row[2]))
    return data

def plot_points(data):
    plt.scatter(data['x1'], data['y1'], color='blue', label='Actual', s=5)
    plt.scatter(data['x2'], data['y2'], color='red', label='Target', s=5)
    plt.xlabel('Column 1')
    plt.ylabel('Column 2 and Column 3')
    plt.title('Data Points')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    filename = "/Users/antoun.serenaa/Desktop/SURE-Local/Project3/data.csv"
    data = read_data_from_csv(filename)
    plot_points(data)