import numpy as np
from sklearn.preprocessing import StandardScaler

# 5 samples (rows), 2 features (columns): age and salary
X_train = np.array([[22,  30000],
                    [25,  42000],
                    [30,  55000],
                    [35,  70000],
                    [40, 100000]])

X_test = np.array([[28,  50000],
                   [45, 120000]])

scaler = StandardScaler().fit(X_train)

# print(f"Train data mean: {scaler_train.mean_}, Train data std: {scaler_train.scale_}")
# print(f"Test data mean: {scaler_test.mean_}, Test data std: {scaler_test.scale_}")

X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(X_train_scaled.mean(axis=0))
print(X_test_scaled.mean(axis=0))
print(X_train_scaled.std(axis=0))
print(X_test_scaled.std(axis=0))