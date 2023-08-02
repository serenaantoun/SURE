import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss

# Load data from data.csv
data = pd.read_csv('data.csv')

# Create a time series object with 'y' as the value and 'x' as the index
time_series = pd.Series(data['y'].values, index=data['x'])

# Perform the Augmented Dickey-Fuller (ADF) test
result_adf = adfuller(time_series)
print("ADF Test:")
print("ADF Statistic:", result_adf[0])
print("p-value:", result_adf[1])
print("Critical Values:", result_adf[4])
