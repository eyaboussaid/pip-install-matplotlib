from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt
# Study hours
x = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
# Scores
y = np.array([20, 40, 60, 80, 100])
# Create model
model = LinearRegression()
# Train model
model.fit(x, y)
# Prediction
prediction = model.predict([[6]])
print("Predicted score:", prediction)
# Graph
plt.scatter(x, y)
plt.plot(x, model.predict(x))
plt.xlabel("Study Hours")
plt.ylabel("Scores")
plt.title("Study Hours vs Scores")
plt.show()
