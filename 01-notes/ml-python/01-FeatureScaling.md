# Preprocessing Data
Date: 2026-12-04
Link: [Link](https://scikit-learn.org/stable/modules/preprocessing.html)

---
## ==🔵`sklearn.preprocessing`==
Provide tools that clean up and reshape data before you give it to model.

#### ==🟡Why Standardization is Important?==
Prevent big numbers to dominate gradient feature

#### ==🟡Transformer Classes in `sklearn`==
- A tool that change data from one form to another form.
- Have `fit` and `transform` method

#### ==🟡Alternative to Scaler==
Use `RobustScaler` instead of `Scaler` if you want to limit the effect of outliers.

#### ==🟡`fit` and `transform`==
Fit is to learn from data, while transform is to apply what was learned.

---
## ==🔵How Standardization can be Applied==

`(data - data_mean) / data_std`

	Zero mean + STD equal to 1 -> Same scale

#### ==🟡Row vs Columns in Array==
```python
data = np.array([[1,2],[3,4],[5,6]])

data.size # (3,2) (samples, features)
```
#### ==🟡`StandardScaler`==
```python
from sklearn import preprocessing
import numpy as np
X_train = np.array([[ 1., -1.,  2.],
                    [ 2.,  0.,  0.],
                    [ 0.,  1., -1.]])
scaler = preprocessing.StandardScaler().fit(X_train)

print(scaler.mean_) # mu of each column

print(scaler.scale_) # std of each column

X_scaled = scaler.transform(X_train)

```

#### ==🟡Disable Centering and Scaling from `StandardScaler`==
```python
StandardScaler(with_mean=False, with_std=False)
```
---
## ==🔵Scaling Features to a Range==

#### ==🟡`MinMaxScaler()`== - `[0,1]`
	(x - min) / (max - min)` 
Weakness: more outlier-sensitive than `StandardScaler`

#### ==🟡`MaxAbsScaler()`== - `[-1,1]`
	x / max(|x|)
Use it when data is already centered around 0

---
## ==🔵Scaling Sparse Data==

**Sparse Data** - Data whose most of the values are zero, empty, or missing.

#### ==🟡How to Store Sparse Data without wasting memory==
CSR (Compressed Sparse Row) -> fast when you work row by row
CSC (Compressed Sparse Column) -> column by column

> [!important] 
> Convert data upstream, don't let libraries to convert your data silently and double your memory use

#### ==🟡How to Scale Sparse Data==
by `MaxAbsScaler()` or `StandardScaler(with_mean=False)`

#### ==🟡Dense vs Sparse==
Dense - write down every single number
Sparse - write down numbers that aren't zero

Choice to make: Stay sparse and skip centering or `.toarray()` and center normally

```python
rows, cols = X.shape
print(rows * cols * 8 / 1e9, "GB") # is it large?
```

| dtype     | bits | bytes per cell |
| --------- | ---- | -------------- |
| `float64` | 64   | 8              |
| `float32` | 32   | 4              |
| `float16` | 16   | 2              |
| `int64`   | 64   | 8              |
| `int32`   | 32   | 4              |
| `int8` | 8 | 1 |

---
## ==🔵Scaling Data with Outliers==

Use `RobustScaler()`, as it uses median and IQR instead of mean and std

**IQR (Interquartile Range)** - spread between 25th and 75th percentile

---
## ==🔵Why Does Scaling Matters in Correlation to Gradient Descent and Penalty==

**Penalty**
If one group of data has a big value in relative to another data, then after training, the coefficient of this data will be relatively small, the same applied either way.

Big weight are penalized more heavily by penalty, which will cause blurry, which data is truly important and unimportant, it is possible that the important ones are being penalized more heavily just because of their weight. ==🟡Standardizing removes the unit effect, so shrinkage reflects importance.==

**Gradient Descent**
Learning rate might not be optimal for either of the data if data are different in size, it will cause zigzag, slow, or divergence during training.

---
## ==🔵Why Scaling is Fitted to Training Data only==

1. **No Leakage** - test information should not influence the result
2. **Compatibility** - test data resembles training data

---