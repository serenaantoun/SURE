import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# Function to read data from CSV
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

# Function to calculate the difference between y2 and y1
def calculate_difference(data):
    diff_values = [y2 - y1 for y1, y2 in zip(data['y1'], data['y2'])]
    return diff_values

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Preprocess the data and get diff_values
    diff_values = calculate_difference(data)

    # Plot the ACF and PACF curves for diff_values
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    # ACF plot for diff_values
    plot_acf(diff_values, lags=100, ax=ax1)
    ax1.set_title('Autocorrelation Function (ACF)')

    # PACF plot for diff_values
    plot_pacf(diff_values, lags=100, ax=ax2)
    ax2.set_title('Partial Autocorrelation Function (PACF)')

    plt.tight_layout()
    plt.show()
