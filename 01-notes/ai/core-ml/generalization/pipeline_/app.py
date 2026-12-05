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
    ("cat", OneHotEncoder(), ["city"])
])

model = Pipeline([("prep", preprocess), ("ridge", Ridge())])

model.fit(X_train, y_train)

ridge = model["ridge"]

prediction = model.predict(X_test)


print(prediction)