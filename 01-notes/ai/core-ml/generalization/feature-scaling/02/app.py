import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, MaxAbsScaler

df = pd.read_csv("scaling_practice.csv")

X = df.drop(columns=["health_score", "split"]).to_numpy()
y = df["health_score"].to_numpy()

scaler_standard = StandardScaler().fit(X)
X_scaled_standard = scaler_standard.transform(X)

print(X_scaled_standard)

scaler_minmax = MinMaxScaler().fit(X)
X_scaled_minmax = scaler_minmax.transform(X)

print(X_scaled_minmax)

scaler_maxabs = MaxAbsScaler().fit(X)
X_scaled_maxabs = scaler_maxabs.transform(X)

print(X_scaled_maxabs)