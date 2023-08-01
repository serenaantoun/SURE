import pandas as pd
import numpy as np
from keras.models import Sequential
from keras.layers import Dense
from keras.layers import LSTM
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from scipy.interpolate import UnivariateSpline
import matplotlib.pyplot as plt
from numpy.polynomial.polynomial import Polynomial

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

# Apply Linear Regression Correction to the trainPredict
x_train = np.array(range(len(trainPredict))).reshape(-1,1)
linear_model = LinearRegression()
linear_model.fit(x_train, trainPredict)
a = linear_model.coef_[0]
b = linear_model.intercept_
trainPredict_corrected = trainPredict - (a*x_train + b)

# Apply the same linear correction to the testPredict
x_test = np.array(range(len(testPredict))).reshape(-1, 1) + len(trainPredict)
a = a.reshape(-1, 1) # If a is a scalar or has a different shape, reshape it accordingly.
testPredict_corrected = testPredict - (a*x_test + b)

# Shift corrected train predictions for plotting
trainPredictPlot_corrected = np.empty_like(dataset)
trainPredictPlot_corrected[:, :] = np.nan
trainPredictPlot_corrected[look_back:len(trainPredict_corrected)+look_back, :] = trainPredict_corrected

# Shift corrected test predictions for plotting
testPredictPlot_corrected = np.empty_like(dataset)
testPredictPlot_corrected[:, :] = np.nan
testPredictPlot_corrected[len(trainPredict_corrected)+look_back:len(trainPredict_corrected)+len(testPredict_corrected)+look_back, :] = testPredict_corrected

# Generate a time vector for plotting the original data
t_all = np.linspace(0, len(dataset) - 1, len(dataset))

# Generate a time vector for plotting the training predictions
t_train = np.linspace(0, len(trainPredict_corrected) - 1, len(trainPredict_corrected))

# Generate a time vector for plotting the testing predictions
t_test = np.linspace(len(trainPredict_corrected), len(dataset) - 1, len(testPredict_corrected))

# Create a new figure for the subplots
fig, axs = plt.subplots(1, 2, figsize=(16, 6))

# Plot the corrected training predictions on first subplot
axs[0].plot(t_train, trainPredict_corrected, 'ko', markersize=3, label='Corrected Training Predictions')

# Plot the corrected testing predictions on first subplot
axs[0].plot(t_test, testPredict_corrected, 'ro', markersize=3, label='Corrected Testing Predictions')

# Add labels, title and legend to the first subplot
axs[0].set_xlabel('Time')
axs[0].set_ylabel('Response')
axs[0].set_title('Corrected Training and Testing Predictions')
axs[0].legend()

# Generate a polynomial fitting (degree 3)
coeffs = np.polyfit(t_test.flatten(), testPredict_corrected.flatten(), 3)
poly = np.poly1d(coeffs)

# Generate an array of x values for the curve
xnew = np.linspace(t_test.min(), t_test.max(), 500)

# Plot the corrected testing predictions and the polynomial fit
axs[1].plot(t_test, testPredict_corrected, 'ro', markersize=3, label='Corrected Testing Predictions')
axs[1].plot(xnew, poly(xnew), 'k-', label='Fitted Curve')

# Add labels, title and legend to the second subplot
axs[1].set_xlabel('Time')
axs[1].set_ylabel('Response')
axs[1].set_title('Corrected Testing Predictions with Fitted Curve')
axs[1].legend()

# Show the plots
plt.show()
