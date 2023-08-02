import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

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
    df = pd.DataFrame({'x': data['x1'], 'diff_values': data['diff_values']})

    # Fit the ARIMA model
    model = ARIMA(df['diff_values'], order=order)
    model_fit = model.fit()

    # Make predictions
    # Adjust the forecasted steps to match the length of the original data
    start_idx = len(df)
    end_idx = start_idx + len(data['x2']) - 1
    predictions = model_fit.predict(start=start_idx, end=end_idx)

    # Calculate the predicted 'diff_values' by adding the forecasted differences to the last observed 'diff_value'
    predicted_diff_values = df['diff_values'].iloc[-1] + np.cumsum(predictions)

    print("Length of Forecasted Data:", len(predicted_diff_values))
    print("Length of Original Data:", len(data['y2']))

    return predicted_diff_values

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Calculate the difference values
    data['diff_values'] = calculate_difference(data)

    # ARIMA Modeling
    order = (1, 5, 1)  # You can change the order based on your model selection
    predicted_diff_values = arima_modeling(data, order)

    # Plot the actual 'diff_values' and the predicted 'diff_values'
    plt.plot(data['x2'], data['diff_values'], label='Actual Diff Values', color='blue', marker='o', markersize=4)
    plt.plot(data['x2'], predicted_diff_values, label='Predicted Diff Values', color='red', marker='x', markersize=4)
    plt.xlabel('X Values')
    plt.ylabel('Diff Values')
    plt.title('Actual vs. Predicted Diff Values')
    plt.legend()
    plt.grid(True)
    plt.show()
