Start Date: 26-11-29

---
## ==🔵How to Plot Simple Graph==

```python
degrees   = [r[0] for r in results]
train_mse = [r[1] for r in results]
test_mse  = [r[2] for r in results]

plt.figure(figsize=(7, 4))
plt.plot(degrees, train_mse, marker="o", label="train error")
plt.plot(degrees, test_mse,  marker="o", label="test error")

plt.xlabel(
```