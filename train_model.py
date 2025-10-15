from sklearn.linear_model import LinearRegression
import numpy as np
import joblib

# Dummy training data
X = np.array([[25, 40], [26, 42], [27, 45], [28, 50], [29, 55]])
y = np.array([1.0, 1.2, 1.3, 1.5, 1.7])  # Example target variable

model = LinearRegression()
model.fit(X, y)
joblib.dump(model, 'model.joblib')
print('Model trained and saved.')
