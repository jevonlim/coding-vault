Date: 2026-12-05
Link: [Link](https://scikit-learn.org/stable/modules/compose.html)
8.1.1.1 - 8.1.1.3 + 8,4

---
---
## ==🔵Keywords==
1. **Transformer**  - changes data into different form
2. **Predictor** - to predict (`Ridge`, `LogisticRegression`)
3. **Estimator** - big family name, any `sklearn` object that learns from data and has `fit` method

---
---
## ==🔵Introduction==

==🟡**Composite Estimator**== - `sklearn` object built of other transformers and estimators.

==🟡**Pipeline**== is used to composing estimators.

---
## ==🔵Pipeline Requirements==

1. All steps ==🟡except the last must be a transformer==
2. ==🟡Last step can be anything==, transformer, predictor, or clustering estimator
---
## ==🔵Benefits of Using Pipeline==

1. ==🟡Convenience and encapsulation==

2. ==🟡Safety== - avoid leaking statistics, ensure same samples are used to train transformers and predictors

---
## ==🔵How to Use Pipeline==

```python
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.decomposition import PCA

estimators = [('reduce_dim', PCA()), ('clf', SVC())]
pipe = Pipeline(estimators)

print(pipe)
```

---
## ==🔵Access Pipeline Steps==
Estimators of pipeline are stored as a list in steps attributes

```python
pipe[:1]
pipe[-1:]
```
---
## ==🔵Tracking Feature Names in Pipeline==

==🟡`get_feature_names_out()`== - tells you the name of columns that come out of a transformer or pipeline

#### Why this is important?
==🟡After data is processed, columns can change== (dropped, created, or renamed)

#### ==🟡Example #1==
```python
from sklearn.preprocessing import OneHotEncoder
import pandas as pd

df = pd.DataFrame({"level": ["pro", "noob", "decent"]})

scaler = OneHotEncoder().fit(df)

print(scaler.get_feature_names_out()) # ['level_decent', 'level_noob', 'level_pro']
```
#### ==🟡Example #2 - on Pipeline==
```python
from sklearn.pipeline import Pipeline
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.feature_selection import SelectKBest
iris = load_iris()
pipe = Pipeline(steps=[
   ('select', SelectKBest(k=2)),
   ('clf', LogisticRegression())])

pipe.fit(iris.data, iris.target)

print(pipe[:-1].get_feature_names_out())
```

---
## ==🔵Access to Nested Parameters==

`set_params()`

```python
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.decomposition import PCA
estimators = [('reduce_dim', PCA()), ('clf', SVC())]
pipe = Pipeline(estimators)

pipe.set_params(clf__C=10) # set SVC(C=10)

print(pipe)
```

---
## ==🔵`ColumnTransformer` for Heterogeneous Data==

Datasets might contain features of different types

#### The Impact of Preprocess Data before hand

Preprocess data before hand might cause ==🟡data leakage== in cross-validation and you ==🟡can't tune preprocessing.==

---
## ==🔵Use `ColumnTransformer`==

Syntax: `(name, transformer, columns)`

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import Ridge

df = pd.DataFrame({
    "age":    [22, 25, 30, 35, 40, 28, 33, 45],
    "income": [30000, 42000, 55000, 70000, 100000, 48000, 62000, 120000],
    "city":   ["London", "Paris", "London", "Paris", "Tokyo", "Tokyo", "London", "Paris"],
    "price":  [200, 260, 310, 380, 520, 290, 350, 600],   # target
})

X = df[["age", "income", "city"]]
y = df["price"]

# first 6 rows train, last 2 rows test
X_train, X_test = X.iloc[:6], X.iloc[6:]
y_train, y_test = y.iloc[:6], y.iloc[6:]

preprocess = ColumnTransformer([
    ("num", StandardScaler(), ["age", "income"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"]),
])

model = Pipeline([
    ("prep", preprocess),
    ("ridge", Ridge(alpha=1)),
])

model.fit(X_train, y_train)

result = model.predict(X_test)

ridge = model["ridge"]

print(ridge.coef_)
print(ridge.intercept_)
```