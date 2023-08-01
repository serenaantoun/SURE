import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt
import numpy as np

# Load the data
data = pd.read_csv('data.csv')

# Specify input features and target variable
features = ['x', 'y']  # Replace 'x' and 'y' with the names of your columns
target = 'target'  # Replace 'target' with the name of your target column

X = data[features]
y = data[target]

# Split the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# Train a Random Forest Regressor
model = RandomForestRegressor(n_estimators=100, random_state=0)
model.fit(X_train, y_train)

# Predict on the test set
predictions = model.predict(X_test)

# Print the Mean Absolute Error
print("Mean Absolute Error: ", mean_absolute_error(y_test, predictions))

# Prepare data for plotting
plot_df = pd.DataFrame({"x": X_test['x'], "actual": y_test, "predicted": predictions})
plot_df = plot_df.sort_values("x")

# Visualize the results in two subplots
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(15, 6))

# Plot actual data
axes[0].scatter(plot_df['x'], plot_df['actual'], color='black', label='Actual')
axes[0].plot(plot_df['x'], plot_df['actual'], color='black')
axes[0].set_title('Actual')
axes[0].legend()

# Plot predicted data
axes[1].scatter(plot_df['x'], plot_df['predicted'], color='blue', label='Predicted')
axes[1].plot(plot_df['x'], plot_df['predicted'], color='blue')
axes[1].set_title('Predicted')
axes[1].legend()

# Show plots
plt.show()
