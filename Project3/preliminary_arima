"""
----------------------------------------------------------
Program: preliminary_arima.py
Researchers: Kennedy Keyes, Kurt Enriquez, Serena Antoun
Description: This file performs a time series analysis using an ARIMA (Autoregressive Integrated Moving Average) model on a given dataset.
Users can analyze manually to confirm if the model is accurate with its predictions, with the goal of the sensor predicting the most 
optimal dosage upon immediate injection.

NOTE: Lines 42 to 45 and 51 to 56 allows the manual analysis...
----------------------------------------------------------
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import pmdarima as pm  # run pip install pmdarima
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error


df = pd.read_csv('data.csv')
y1 = np.array(df['y'])
y2 = np.array(df['target'])

# Normalize data selected based on where biggest dip was in the curve
y1_norm = y1/y1[78]
y2_norm = y2/y2[78]

y = y2_norm - y1_norm
t = np.array(df['x'])

# Determines pdq values for the data set
model = pm.auto_arima(y, seasonal=False, stepwise=True, suppress_warnings=True)

# prints out pdq values
print(f"Best pdq values: ({model.order[0]}, {model.order[1]}, {model.order[2]})")

y = pd.Series(y)
train_data = y.iloc[:-30] #select the 1st to (n-30)th element of the array
test_data = y.iloc[-30:] #select 30th to last element of array

# Analyze results from ARIMA table
model = ARIMA(y, order=(1,2,2))
model = model.fit() # implements the use of optimization algorithm to improve accuracy of predictions
model.summary()

# Based on pdq values, manually model ARIMA
manual_model = ARIMA(y, order=(1, 2, 2))
manual_model = manual_model.fit()

# Validate model robustness through MSE test
start=len(train_data)
end=len(train_data) + len(test_data) - 1
forecast = model.predict(start=start, end=end, typ='levels')
mse = mean_squared_error(test_data,forecast)
print(mse)

data = {'time':t, 'V':y}
df = pd.DataFrame(data)
start=len(train_data)
end=len(train_data) + len(test_data) - 1
pred = model.predict(start=start, end=end, typ='levels')

# Plot Zoomed in Prediction and Mean
pred.plot(legend=True)
test_data.plot(legend = True, label = 'test data')

# Zoomed out prediction plot
pred = model.predict(start=start, end=end, typ='levels')
pred.plot(legend=True)
y.plot(legend=True)
