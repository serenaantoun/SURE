import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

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


def arima_modeling(data, order):
   
    # Convert the preprocessed data to a Pandas DataFrame
    df = pd.DataFrame({'x': data['x1'], 'diff_values': calculate_difference(data)})
    
    # Fit the ARIMA model
    model = ARIMA(df['diff_values'], order=order)
    model_fit = model.fit()

    # Make predictions
    # Adjust the forecasted steps to match the length of the original data
    start_idx = len(df)
    end_idx = start_idx + len(data['x2']) - 1
    predictions = model_fit.predict(start=start_idx, end=end_idx)

    # Calculate the predicted 'target' values by adding the forecasted differences to the 'y' values
    predicted_target = df['diff_values'].iloc[-1] + np.cumsum(predictions)


    print("Length of Forecasted Data:", len(predicted_target))
    print("Length of Original Data:", len(data['y2']))

    return predicted_target

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Preprocess the data
    preprocessed_data = read_data_from_csv(filename)

    # ARIMA Modeling
    order = (1, 5, 1)  # You can change the order based on your model selection
    predicted_target = arima_modeling(preprocessed_data, order)

    # Calculate the difference values
    diff_values = calculate_difference(preprocessed_data)

    # Plot the actual 'target' values and the predicted 'target' values
    plt.plot(data['x2'], data['y2'], label='Actual Target', color='blue', marker='o', markersize=4)
    plt.plot(data['x2'], predicted_target, label='Predicted Target', color='red', marker='x', markersize=4)
    plt.xlabel('X Values')
    plt.ylabel('Target Values')
    plt.title('Actual vs. Predicted Target Values')
    plt.legend()
    plt.grid(True)
    plt.show()

    """
    # Plot the difference values
    plt.plot(data['x2'], diff_values, color='green', label='Difference of Y Values', linewidth=2)
    plt.xlabel('X Values')
    plt.ylabel('Difference')
    plt.title('Difference between Actual and Target')
    plt.legend()
    plt.grid(True)
    plt.show()
    """
