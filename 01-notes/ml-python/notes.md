Start Date: 2026-11-26

## ==🔵Terms for ML==

1. **==🟡Model overfits==** - train accuracy much higher than test accuracy
	Overfit means the model fit training data too closely (including noises), instead learning the real pattern.
2. ==🟡**Regularization**== - penalty on large weights, strong regularization means strong penalty on large weights, so big weights only kept if it improves a lot.
3. ==🟡`sklearn`== - scikit-learn

---
## ==🔵Use 'make_pipeline', 'StandardScaler()' and 'LogisticRegression' Function

```python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

model = make_pipeline(StandardScaler(), LogisticRegression(C=1e6, max_iter=1000))
model.fit(x_train, y_train)
pred = model.predict(x_test)
accuracy = np.mean(pred == y_test) * 100
```

C is inverse regularization, large C -> weak regularization -> more freedom

---
## ==🔵Use `RepeatedStratifiedFold`==
	It is a tool that decideds how to split your data for cross validation.
	Stratified makes each fold roughly the same ratio of class from overall data.

```python
cv = RepeatedStratifiedFold(n_splits=5, n_repeats=10, random_state=0)
```

`n_splits=5` means split data into 5 folds (20 rows means 5 folds of 4 rows)
`n_repeats=10` means to repeat fold process 10 times
`random_state=0` makes the shuffles reproducible

---
## ==🔵Run `sklearn cross_val_score` (full)==

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score


protein  = np.array([520, 610, 680, 750, 820, 900, 560, 640, 700, 780, 850, 950, 480, 590, 720, 800, 880, 1000, 660, 740])
exercise = np.array([90, 200, 120, 160, 240, 180, 60, 140, 220, 100, 130, 260, 40, 170, 80, 210, 150, 300, 190, 110])
height   = np.array([161.5, 167.3, 171.2, 171.5, 182.2, 176.8, 161.2, 170.5, 173.1, 172.9, 172.9, 187.1, 154.4, 169.3, 167.4, 179.4, 174.9, 192.5, 169.6, 170.7])

X = np.column_stack([protein, exercise])
y = (height > np.median(height)).astype(int)

model = make_pipeline(StandardScaler(), LogisticRegression(C=1e6, max_iter=1000))

cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=0)
scores = cross_val_score(model, X, y, cv=cv, scoring="accuracy")

print(f"Test accuracy: {scores.mean()*100:.1f}% ± {scores.std()*100:.1f}")

```

## Apply Ridge Regression with `sklearn`
```python
from sklearn.linear_model import Ridge, LinearRegression

for lam in lambdas:
    w, b, _ = train(x_train, y_train, lam)
    model = LinearRegression() if lam == 0 else Ridge(alpha=lam)
    model.fit(x_train, y_train)

    print(lam, np.max(np.abs(w - model.coef_)), abs(b - model.intercept_))
```