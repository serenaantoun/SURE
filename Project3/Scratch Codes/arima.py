import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

def read_data_from_csv(filename):
    data = {'x': [], 'y1': [], 'x2': [], 'y2': []}
    with open(filename, 'r') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip the header row
        for row in reader:
            if len(row) >= 3:
                x_val = float(row[0])
                y_val_1 = float(row[1]) / 190.7386421
                y_val_2 = float(row[2]) / 408.2706342
                data['x'].append(x_val)
                data['y1'].append(y_val_1)
                data['x2'].append(x_val)
                data['y2'].append(y_val_2)
    return data

def calculate_difference(data):
    diff_values = [y2 - y1 for y1, y2 in zip(data['y1'], data['y2'])]
    return diff_values

def split_data(data, split_x):
    train_data = {'x': [], 'diff_values': []}
    test_data = {'x': [], 'diff_values': []}
    for x, diff_value in zip(data['x'], data['diff_values']):
        if x <= split_x:
            train_data['x'].append(x)
            train_data['diff_values'].append(diff_value)
        else:
            test_data['x'].append(x)
            test_data['diff_values'].append(diff_value)
    return train_data, test_data

def arima_modeling(train_data, order):
    # Convert the training data to a Pandas DataFrame
    df_train = pd.DataFrame({'x': train_data['x'], 'diff_values': train_data['diff_values']})
    
    # Fit the ARIMA model
    model = ARIMA(df_train['diff_values'], order=order)
    model_fit = model.fit()

    return model_fit

def arima_prediction(model_fit, future_steps):
    # Make predictions
    predictions = model_fit.forecast(steps=future_steps)

    # Calculate the predicted 'diff_values' by adding the forecasted differences to the last observed 'diff_value'
    predicted_diff_values = np.concatenate((model_fit.fittedvalues, np.cumsum(predictions)))

    print("Length of Forecasted Data:", len(predicted_diff_values))

    return predicted_diff_values

if __name__ == "__main__":
    filename = "data.csv"
    data = read_data_from_csv(filename)

    # Calculate the difference values
    data['diff_values'] = calculate_difference(data)


    # Split the data into training and test sets
    split_x = 43.5
    train_data, test_data = split_data(data, split_x)

    # ARIMA Modeling
    order = (1, 5, 1)  # You can change the order based on your model selection
    model_fit = arima_modeling(train_data, order)

    # ARIMA Prediction
    future_steps = len(test_data['x'])
    predicted_diff_values = arima_prediction(model_fit, future_steps)

    # Plot the actual 'diff_values' and the predicted 'diff_values'
plt.plot(data['x'], data['diff_values'], label='Actual Diff Values', color='blue', marker='o', markersize=4)
plt.plot(test_data['x'], predicted_diff_values[:len(test_data['x'])], label='Predicted Diff Values', color='red', marker='x', markersize=4)
plt.xlabel('X Values')
plt.ylabel('Diff Values')
plt.title('Actual vs. Predicted Diff Values')
plt.legend()
plt.grid(True)
print(model_fit.summary())
plt.show()


