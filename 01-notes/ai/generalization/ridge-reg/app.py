import numpy as np
import pandas as pd

def train(x, y, l, lr=0.1, steps=1000):
    n, d = x.shape
    w = np.zeros(d)
    b = 0.0
    for _ in range(steps):
        if l > 0:
            lr = min(lr, (0.5 * n) / l) # Make lr small when lambda is large
        slope_w = (2/n) * ((x.T @ (x @ w + b - y))) + (2/n) * l * w
        slope_b = 2 * (np.mean(x @ w + b - y))

        w = w - lr * slope_w
        b = b - lr * slope_b

    return w, b, l


df = pd.read_csv("ridge_data.csv")
train_df = df[df["split"] == "train"]
test_df = df[df["split"] == "test"]

parameters = []
train_mse = []

x_train = train_df.drop(columns=["y","split"]).to_numpy()
mu, std = np.mean(x_train, axis=0), x_train.std(axis=0)
x_train = (x_train - mu) / std
y_train = train_df["y"].to_numpy()


x_test = test_df.drop(columns=["y","split"]).to_numpy()
x_test = (x_test - mu) / std 
y_test = test_df["y"].to_numpy()

lambdas = [0, 0.001, 0.01, 0.1, 1, 10, 100, 1000]

for lam in lambdas:
    w, b, l = train(x_train, y_train, lam)
    parameters.append((w, b, l))

for param in parameters:
    mse = np.sum((x_train @ param[0] + param[1] - y_train) ** 2)
    train_mse.append((param[2], mse))

print(train_mse)


# wx + b - y

