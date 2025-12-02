
import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

X = np.array([[1],[2],[3],[4],[5],[6]])
y = np.array([500, 520, 540, 560, 590, 620])

model = LinearRegression()
model.fit(X, y)

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved.")
