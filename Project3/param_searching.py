import csv
import numpy as np
import random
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

def arima_modeling(diff_values, order):
    model = ARIMA(diff_values, order=order)
    model_fit = model.fit()
    return model_fit

def evaluate_arima_model(model_fit, test_diff_values):
    predictions = model_fit.forecast(steps=len(test_diff_values))
    predicted_diff_values = np.array(predictions)
    return predicted_diff_values

def mean_squared_error(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

def random_search_arima(diff_values, num_iterations=30):
    best_mse = float('inf')
    best_order = None

    for _ in range(num_iterations):
        p = random.randint(0, 5)
        d = random.randint(0, 5)
        q = random.randint(0, 5)
        order = (p, d, q)

        model_fit = arima_modeling(diff_values, order)
        predicted_diff_values = evaluate_arima_model(model_fit, diff_values)

        mse = mean_squared_error(diff_values, predicted_diff_values)
        if mse < best_mse:
            best_mse = mse
            best_order = order

    return best_order

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Calculate the difference values
    diff_values = calculate_difference(data)

    # Split the data into training and testing sets based on the X value
    training_x = 45.15
    train_diff_values = [diff_values[i] for i in range(len(data['x1'])) if data['x1'][i] <= training_x]
    test_diff_values = [diff_values[i] for i in range(len(data['x1'])) if data['x1'][i] > training_x]

    # Random Search for ARIMA hyperparameters
    best_order = random_search_arima(train_diff_values)
    print("Best ARIMA Order:", best_order)
