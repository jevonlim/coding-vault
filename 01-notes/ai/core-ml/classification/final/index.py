import numpy as np

def sigma(z):
    return 1 / (1 + np.exp(-z))

def train(x, y, losses, lr=0.1, steps=1000):
    n, d = x.shape
    w = np.zeros(d)
    b = 0.0
    for _ in range(steps):
        z = x @ w + b
        p = sigma(z)
        loss = -np.mean(y * np.log(p) + (1-y) * np.log(1-p))
        losses.append(loss)

        gradient_w = (x.T @ (p-y)) / n
        gradient_b = np.mean(p-y)
        w = w - gradient_w * lr
        b = b - gradient_b * lr

    return w,b


minutes = np.array([10,14,12,4,5,13,1,12,12,8,5,5,5,7,8,9,15,12,10,15,4,3,10,2,1,8,8,14,10,8,8,4,1,4,11,4,6,1,13,3])
pages   = np.array([7,9,8,1,5,11,1,10,8,5,9,6,2,6,7,6,11,8,8,13,3,4,6,3,1,5,6,11,10,3,4,5,1,3,7,7,7,2,8,3])
bought  = np.array([1,1,1,0,0,1,0,1,1,1,1,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,1,1,0,0,0,0,0,1,0,0,0,1,0])
losses = []
train_accs = []
test_accs = []

X = np.column_stack([minutes, pages])   # shape (40, 2)
y = bought                              # shape (40,)


import matplotlib.pyplot as plt

# # Single run for the loss curve: all data, fresh list
# x_all = (X - X.mean(axis=0)) / X.std(axis=0)
# curve = []                                    # new, empty list
# w_all, b_all = train(x_all, y, curve)

# print("first loss:", curve[0])                # about 0.693
# print("last loss: ", curve[-1])
# print("falls every step:", all(np.diff(curve) < 0))

# plt.plot(curve)
# plt.xlabel("step")
# plt.ylabel("loss")
# plt.show()

for seed in range(20):
    # Random index to separate train and test data
    rng = np.random.default_rng(seed)
    idx = rng.permutation(40)
    train_idx = idx[:30]
    test_idx = idx[30:]

    # Train data
    x_train = X[train_idx]
    mu = np.mean(x_train, axis=0)
    std = np.std(x_train, axis=0)
    x_train = (x_train - mu) / std
    y_train = y[train_idx]

    # Test data
    x_test = X[test_idx]
    x_test = (x_test - mu) / std
    y_test = y[test_idx]

    w, b = train(x_train, y_train, losses)

    # Calculate train accuracy
    z_tr = x_train @ w + b
    p_tr = sigma(z_tr)
    pred_tr = (p_tr > 0.5).astype(int)
    tr_acc = np.mean(pred_tr == y_train)*100
    train_accs.append(tr_acc)

    # Calculate test accuracy
    z_te = x_test @ w + b
    p_te = sigma(z_te)
    pred_te = (p_te > 0.5).astype(int)
    te_acc = np.mean(pred_te == y_test)*100
    test_accs.append(te_acc)


print(f"Training Accuracy: {np.mean(train_accs):.1f}% ± {np.std(train_accs):.1f}")
print(f"Testing Accuracy: {np.mean(test_accs):.1f}% ± {np.std(test_accs):.1f}")

