"""
----------------------------------------------------------
Program: lstm_model.py
Researchers: Kennedy Keyes, Kurt Enriquez, Serena Antoun
Description: This file is practice for training and testing our prediction data with the LSTM time-series model.
Users can change data.csv for different visualization. Everything will be printed in files for comparison.

NOTE: Currently no images are printed, the data needs rotation, and the prediction is not 100% accurate but close...
----------------------------------------------------------
"""

import pandas as pd
import numpy as np
from keras.models import Sequential
from keras.layers import Dense
from keras.layers import LSTM
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv('data.csv')
dataset = data.iloc[:, -1].values.reshape(-1, 1)

# Normalize the dataset
scaler = MinMaxScaler(feature_range=(0, 1))
dataset = scaler.fit_transform(dataset)

# Split into train and test sets
train_size = int(len(dataset) * 0.43)
test_size = len(dataset) - train_size
train, test = dataset[0:train_size, :], dataset[train_size:len(dataset), :]

# Convert an array of values into a dataset matrix
def create_dataset(dataset, look_back=1):
    dataX, dataY = [], []
    for i in range(len(dataset)-look_back-1):
        a = dataset[i:(i+look_back), 0]
        dataX.append(a)
        dataY.append(dataset[i + look_back, 0])
    return np.array(dataX), np.array(dataY)

# Reshape into X=t and Y=t+1
look_back = 1
trainX, trainY = create_dataset(train, look_back)
testX, testY = create_dataset(test, look_back)

# Reshape input to be [samples, time steps, features]
trainX = np.reshape(trainX, (trainX.shape[0], 1, trainX.shape[1]))
testX = np.reshape(testX, (testX.shape[0], 1, testX.shape[1]))

# Create and fit the LSTM network
model = Sequential()
model.add(LSTM(50, return_sequences=True, input_shape=(1, look_back))) # Increase units, add return_sequences=True for stacking
model.add(LSTM(50)) # Add second LSTM layer
model.add(Dense(1))
model.compile(loss='mean_squared_error', optimizer='adam')
model.fit(trainX, trainY, epochs=200, batch_size=1, verbose=2) # Increase epochs

# Make predictions
trainPredict = model.predict(trainX)
testPredict = model.predict(testX)

# Invert predictions
trainPredict = scaler.inverse_transform(trainPredict)
trainY = scaler.inverse_transform([trainY])
testPredict = scaler.inverse_transform(testPredict)
testY = scaler.inverse_transform([testY])

# Shift train predictions for plotting
trainPredictPlot = np.empty_like(dataset)
trainPredictPlot[:, :] = np.nan
trainPredictPlot[look_back:len(trainPredict)+look_back, :] = trainPredict

# Shift test predictions for plotting
testPredictPlot = np.empty_like(dataset)
testPredictPlot[:, :] = np.nan
testPredictPlot[len(trainPredict)+(look_back*2)+1:len(dataset)-1, :] = testPredict

# Generate a time vector for plotting the original data
t_all = np.linspace(0, len(dataset) - 1, len(dataset))

# Generate a time vector for plotting the testing predictions
t_test = np.linspace(len(dataset) - len(testPredict), len(dataset) - 1, len(testPredict))

# Compute the minimum and maximum values of the y-axis from the original dataset
y_min = scaler.inverse_transform(dataset).min()
y_max = scaler.inverse_transform(dataset).max()

# Create subplots with even sizes and adjust layout
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Plot original data and testing predictions in the first subplot
ax1.plot(t_all, scaler.inverse_transform(dataset), 'ko', markersize=3, label='Training Data')
ax1.plot(t_test, testPredict, 'r', label='Testing Predictions')

# Create a solid smooth curve for the testing predictions using polynomial interpolation
smooth_curve = np.polyfit(t_test, testPredict[:, 0], deg=3)  # You can adjust the degree for different levels of smoothness
smooth_predictions = np.polyval(smooth_curve, t_test)

ax2.set_xlabel('Time')
ax1.set_ylabel('Response')
ax1.set_title('Training Data and Testing Predictions')
ax1.legend()

# Set y-axis limits for the first subplot based on the range of the data
y_pad = 0.05 * (y_max - y_min)  # Adding a padding for better visualization
ax1.set_ylim(y_min - y_pad, y_max + y_pad)

# Plot original data and testing predictions in the second subplot
ax2.plot(t_test, scaler.inverse_transform(dataset[len(dataset)-len(testPredict):]), 'ko', markersize=3, label='Training Data')

ax2.plot(t_test, smooth_predictions, 'r', label='Smooth Testing Curve')  # Reuse the smooth_predictions from above
ax2.set_xlabel('Time')
ax1.set_ylabel('Response')
ax2.set_title('Training Data and Testing Curve')
ax2.legend()

# Set y-axis limits for the second subplot based on the range of the data
ax2.set_ylim(y_min - y_pad, y_max + y_pad)

plt.tight_layout()
plt.show()