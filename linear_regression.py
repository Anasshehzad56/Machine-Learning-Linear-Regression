print("Lab # 10 Task # 3")
print("Anas Shahzad")
print("Date 29/05/2026\n")

print("Implementation of Linear Regression")

import numpy as np
import sklearn.linear_model as sl

X = np.array([1, 2, 3, 4, 5]).reshape(5, 1)  # Study Hours
y = np.array([20, 40, 60, 80, 100])          # Marks

# Create Model
model = sl.LinearRegression()

# Train Model
model.fit(X, y)

# Prediction for 6 hours study
prediction = model.predict([[6]])
print("Predicted Marks =", prediction[0])

# Get slope (m)
m = model.coef_

# Get intercept (c)
c = model.intercept_

print("Slope (m):", m)
print("Intercept (c):", c)