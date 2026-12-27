import numpy as np
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
class LinearRegression:
  def __init__(self, lr=0.01, n_iters=1000):
     self.lr = lr
     self.n_iters = n_iters
     self.weights = None
     self.bias = None
  def fit(self, X, y):
     n_samples, n_features = X.shape
     self.weights = np.zeros(n_features)
     self.bias = 0
     for _ in range(self.n_iters):
        y_pred = np.dot(X, self.weights) + self.bias
        dw = (1 / n_samples) * np.dot(X.T, (y_pred - y))
        db = (1 / n_samples) * np.sum(y_pred - y)
        self.weights -= self.lr * dw
        self.bias -= self.lr * db
     return self
  def predict(self, X):
     return np.dot(X, self.weights) + self.bias
X, y = make_regression(n_samples=100, n_features=1, noise=10, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression(lr=0.01, n_iters=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Weights:", model.weights[0].round(2))
print("Bias:", model.bias.round(2))
print("R² Score:", r2_score(y_test, y_pred).round(3))
print("MSE:", mean_squared_error(y_test, y_pred).round(2))