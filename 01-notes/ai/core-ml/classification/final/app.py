import numpy as np
from sklearn.metrics import recall_score, precision_score, f1_score, confusion_matrix


def sigma(z):
    return 1 / (1 + np.exp(-z))

def train(x, y, lr=0.1, steps=1000):
    n, d = x.shape
    w = np.zeros(d)
    b = 0

    for _ in range(steps):
        z = x @ w + b
        p = sigma(z)

        gradient_w = (x.T @ (p-y)) / n
        gradient_b = np.mean(p-y)

        w = w - gradient_w * lr
        b = b - gradient_b * lr
    return w, b

hours    = np.array([4, 10, 7, 15, 12, 3, 18, 9, 6, 14, 20, 5, 11, 8, 16, 2, 13, 17, 7, 10])   # study hours per week
sessions = np.array([2, 5, 3, 6, 4, 1, 7, 3, 4, 5, 6, 2, 6, 2, 4, 2, 3, 5, 5, 4])              # learning sessions per week
score    = np.array([55, 70, 63, 83, 78, 47, 91, 68, 58, 80, 94, 59, 74, 60, 84, 51, 72, 88, 67, 73])  # exam score (0-100)

X = np.column_stack([hours, sessions])   # shape (20, 2)
y = score                                # shape (20,)
train_accuracy = []
test_accuracy = []
all_true = []
all_pred = []

# Repeat cross validation and review score for the ML method
for seed in range(20):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(20)
    train_idx = idx[:15]
    test_idx = idx[15:]

    x_train = X[train_idx]

    mu = x_train.mean(axis=0)
    std = x_train.std(axis=0)

    x_train = (x_train - mu) / std

    y_train = y[train_idx]
    y_train = (y_train > 70).astype(int)

    x_test = X[test_idx]
    x_test = (x_test - mu) / (std)

    y_test = y[test_idx]
    y_test = (y_test > 70).astype(int)

    # Training
    w, b = train(x_train, y_train)
    z_train = x_train @ w + b
    p_train = sigma(z_train)
    train_pred = (p_train > 0.5).astype(int)
    train_acc = np.mean((train_pred == y_train)) * 100
    train_accuracy.append(train_acc)

    # Testing
    z_test = x_test @ w + b
    p_test = sigma(z_test)
    test_pred = (p_test > 0.5).astype(int)
    test_acc = np.mean((test_pred == y_test)) * 100
    test_accuracy.append(test_acc)
    all_true.extend(y_test)
    all_pred.extend(test_pred)

print(f"Confusion Matrix: {confusion_matrix(all_true, all_pred)}")
print(f"Recall Score: {recall_score(all_true, all_pred)}")
print(f"Precision Score: {precision_score(all_true, all_pred)}")
print(f"F1 Score: {f1_score(all_true, all_pred)}")

print(f"Train Accuracy Average: {np.mean(train_accuracy)} ± {np.std(train_accuracy)}")
print(f"Test Accuracy Average: {np.mean(test_accuracy)} ± {np.std(test_accuracy)}")

