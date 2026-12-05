import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge

df = pd.read_csv("protein_data.csv")
X = df.drop(columns="gain_kg").to_numpy()
y = df["gain_kg"].to_numpy()
alpha = 100

model_raw = Ridge(alpha=alpha).fit(X, y)

scaler = StandardScaler().fit(X)
X_scaled = scaler.transform(X)
model_scaled = Ridge(alpha=alpha).fit(X_scaled, y)

print(f"Model Raw Coeff: {model_raw.coef_}. Model Raw Intercept: {model_raw.intercept_}")
print(f"Model Scaled Coeff: {model_scaled.coef_}. Model Raw Intercept: {model_scaled.intercept_}")

