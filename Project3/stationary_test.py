"""
This program performs the Augmented Dickey-Fuller (ADF) test to check if a time series is stationary.
This program calculates the ADF Statistic and the p-value. Check the ADF Documentation for instruction 
on how to interpret the results of the ADF test.
"""

import pandas as pd
from statsmodels.tsa.stattools import adfuller

# Load data from the CSV file 'data.csv'
data = pd.read_csv('data.csv')

# Create a time series object using 'y' as values and 'x' as the index
time_series = pd.Series(data['y'].values, index=data['x'])

# Perform the Augmented Dickey-Fuller (ADF) test
result_adf = adfuller(time_series)

# Print the results of the ADF test
print("Augmented Dickey-Fuller Test:")
print("ADF Statistic:", result_adf[0])  # Test statistic
print("p-value:", result_adf[1])        # p-value
print("Critical Values:", result_adf[4])  # Critical values at different significance levels
