import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import numpy as np

# Load data from CSV file
def load_data(file_path):
    df = pd.read_csv("file_path")
    x_blue = df['x'].values
    y_blue = df['y'].values
    actual_y_red = df['target'].values
    return x_blue, y_blue, actual_y_red

# Calculate the slope of the line (orange line of best fit)
def calculate_slope(x, y):
    m = (np.mean(x) * np.mean(y) - np.mean(x*y)) / (np.mean(x)**2 - np.mean(x**2))
    return m

# Shift the line to have zero slope
def shift_line(x, y):
    m = calculate_slope(x, y)
    y_shifted = y - m * x
    return y_shifted

# Main function to plot the curves using ARIMA
def plot_curves_arima(x_blue, y_blue, actual_y_red):
    model = ARIMA(actual_y_red, order=(5, 1, 0))  # Use ARIMA with (p, d, q) = (5, 1, 0)
    model_fit = model.fit()
    predicted_y_red = model_fit.predict(start=1, end=len(actual_y_red), typ='levels')

    # Shift the orange line to have zero slope
    y_blue_shifted = shift_line(x_blue, y_blue)
    actual_y_red_shifted = shift_line(x_blue, actual_y_red)
    predicted_y_red_shifted = shift_line(x_blue, predicted_y_red)

    plt.figure(figsize=(10, 6))
    plt.scatter(x_blue, y_blue, label='Actual', color='blue', marker='o', s=3)
    plt.plot(x_blue, y_blue_shifted, label='Shifted Orange Line', color='orange')
    plt.plot(x_blue, actual_y_red_shifted, label='Shifted Target', color='red')
    plt.plot(x_blue, predicted_y_red_shifted, label='Shifted Prediction', color='green')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.title('Actual and Predicted Curves (ARIMA)')
    plt.legend()

    # Calculate R-squared value for the prediction
    r_squared = np.corrcoef(actual_y_red_shifted, predicted_y_red_shifted)[0, 1] ** 2
    print(f"R-squared value: {r_squared:.4f}")

    plt.show()

def main():
    # Load data from CSV file
    file_path = 'data.csv'  # Replace 'data.csv' with the correct path to your CSV file
    x_blue, y_blue, actual_y_red = load_data(file_path)

    # Plot the curves using ARIMA
    plot_curves_arima(x_blue, y_blue, actual_y_red)

if __name__ == "__main__":
    main()
