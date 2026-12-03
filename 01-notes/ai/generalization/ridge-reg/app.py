import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge, LinearRegression

# TRAIN FUNCTION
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

# CLEAN DATA
df = pd.read_csv("ridge_data.csv")
train_df = df[df["split"] == "train"]
test_df = df[df["split"] == "test"]

train_mse = [] # (lambda, score)
test_mse = [] # (lambda, score)

# SPLIT TRAIN AND TEST DATA
x_train = train_df.drop(columns=["y","split"]).to_numpy()
mu, std = np.mean(x_train, axis=0), x_train.std(axis=0)
x_train = (x_train - mu) / std
y_train = train_df["y"].to_numpy()


x_test = test_df.drop(columns=["y","split"]).to_numpy()
x_test = (x_test - mu) / std 
y_test = test_df["y"].to_numpy()


# SPLIT TRAIN DATA INTO K-FOLDS
n_folds = 5
rng = np.random.default_rng(0)
idx = rng.permutation(30)
folds = np.array_split(idx, n_folds)

# CROSS VALIDATION, PICK THE BEST LAMBDA
lambda_score = [] # (lambda, error)
lambdas = [0, 0.001, 0.01, 0.1, 1, 10, 100, 1000]

for lam in lambdas:
    error_list = []
    for i in range(n_folds):
        val_idx = folds[i]
        tr_idx = np.concatenate([folds[j] for j in range(n_folds) if j != i]) # train idx

        x_val = x_train[val_idx] # x validation
        y_val = y_train[val_idx] # y validation
        x_tr = x_train[tr_idx] # x train
        y_tr = y_train[tr_idx]  # y train

        # SCALE X
        mu, std = np.mean(x_tr, axis=0), np.std(x_tr, axis=0)
        x_tr = (x_tr - mu) / std
        x_val = (x_val - mu) / std

        # TRAIN DATA
        w, b, l = train(x_tr, y_tr, lam)

        # MSE
        pred = x_val @ w + b
        error = np.mean((pred - y_val) ** 2)
        error_list.append(error)

    # GET AVERAGE LAMBDA SCORE
    score = np.mean(error_list)
    lambda_score.append((lam, score))

# PICK THE BEST LAMBDA
lambda_w, score_w = min(lambda_score, key=lambda x: x[1])

# TRAIN LAMBDA = 0 AND BEST LAMBDA AND GET TRAINING MSE
w_0, b_0, l0 = train(x_train, y_train, 0)
pred_train_0 = (x_train @ w_0 + b_0)
train_0_score = np.mean((pred_train_0 - y_train) ** 2)
train_mse.append((l0, train_0_score))

pred_test_0 = (x_test @ w_0 + b_0)
test_0_score = np.mean((pred_test_0 - y_test) ** 2)
test_mse.append((l0, test_0_score))


w_w, b_w, lw = train(x_train, y_train, lambda_w)
pred_train_w = (x_train @ w_w + b_w)
train_w_score = np.mean((pred_train_w - y_train) ** 2)
train_mse.append((lw, train_w_score))


pred_test_w = (x_test @ w_w + b_w)
test_w_score = np.mean((pred_test_w - y_test) ** 2)
test_mse.append((lw, test_w_score))

for tr_score, ts_score in zip(train_mse, test_mse):
    print(f"{tr_score[0]}: train {tr_score[1]:.2f}, test {ts_score[1]:.2f}")

for lam in lambdas:
    w, b, _ = train(x_train, y_train, lam)
    model = LinearRegression() if lam == 0 else Ridge(alpha=lam)
    model.fit(x_train, y_train)

    print(lam, np.max(np.abs(w - model.coef_)), abs(b - model.intercept_))