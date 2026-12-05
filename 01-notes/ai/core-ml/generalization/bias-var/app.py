import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
x = rng.uniform(0, 2*np.pi, size=30)

x_test = rng.uniform(0, 2*np.pi, size=200)

y_clean = np.sin(x)
y = y_clean + rng.normal(0, 0.2, size=30)

y_clean_test = np.sin(x_test)
y_test = y_clean_test + rng.normal(0, 0.2, size=200)

results = []

for deg in [1,3,9,15]:
    coeffs = np.polyfit(x, y, deg)
    pred = np.polyval(coeffs, x)
    train_err = np.sum((pred-y) ** 2) / 30
    pred_test = np.polyval(coeffs, x_test)
    test_err = np.sum((pred_test-y_test) ** 2 ) / 200 

    results.append((deg, train_err, test_err))

print(f"{'degree':>6} {'train MSE':>12} {'test MSE':>12}")

for deg, train_err, test_err in results:
    print(f"{deg:>6} {train_err:>12.4f} {test_err:>12.4f}")

# Plot Graph

degrees   = [r[0] for r in results]
train_mse = [r[1] for r in results]
test_mse  = [r[2] for r in results]

plt.figure(figsize=(7, 4))
plt.plot(degrees, train_mse, marker="o", label="train error")
plt.plot(degrees, test_mse,  marker="o", label="test error")

plt.xlabel("polynomial degree")
plt.ylabel("MSE")
plt.title("Train vs test error")
plt.legend()
plt.show()