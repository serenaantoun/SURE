import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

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

def plot_acf_pacf(data):
    # Plot ACF and PACF
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

    # ACF plot
    plot_acf(data['y2'], lags=30, ax=ax1)
    ax1.set_title('Autocorrelation Function (ACF)')

    # PACF plot
    plot_pacf(data['y2'], lags=30, ax=ax2)
    ax2.set_title('Partial Autocorrelation Function (PACF)')

    plt.show()

def arima_modeling(data, order):
    # Convert the preprocessed data to a Pandas DataFrame
    df = pd.DataFrame({'x': data['x1'], 'diff_values': calculate_difference(data)})
    
    # Fit the ARIMA model
    model = ARIMA(df['diff_values'], order=order)
    model_fit = model.fit()

    # Make predictions
    predictions = model_fit.forecast(steps=len(df))  # Forecast the same number of steps as the original data

    # Calculate the predicted 'target' values by adding the forecasted differences to the 'y' values
    predicted_target = df['diff_values'] + predictions

    return predicted_target

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Preprocess the data
    preprocessed_data = read_data_from_csv(filename)

    # Perform ACF and PACF analysis
    plot_acf_pacf(preprocessed_data)

    # ARIMA Modeling
    order = (1, 0, 1)  # Replace with the order based on ACF and PACF analysis
    predicted_target = arima_modeling(preprocessed_data, order)

    # Plot the actual 'target' values and the predicted 'target' values
    plt.plot(data['x2'], data['y2'], label='Actual Target', color='blue', marker='o', markersize=4)
    plt.plot(data['x2'], predicted_target, label='Predicted Target', color='red', marker='x', markersize=4)
    plt.xlabel('X Values')
    plt.ylabel('Target Values')
    plt.title('Actual vs. Predicted Target Values')
    plt.legend()
    plt.grid(True)
    plt.show()
