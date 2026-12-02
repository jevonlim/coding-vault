import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score

protein  = np.array([520, 610, 680, 750, 820, 900, 560, 640, 700, 780, 850, 950, 480, 590, 720, 800, 880, 1000, 660, 740])
exercise = np.array([90, 200, 120, 160, 240, 180, 60, 140, 220, 100, 130, 260, 40, 170, 80, 210, 150, 300, 190, 110])
height   = np.array([161.5, 167.3, 171.2, 171.5, 182.2, 176.8, 161.2, 170.5, 173.1, 172.9, 172.9, 187.1, 154.4, 169.3, 167.4, 179.4, 174.9, 192.5, 169.6, 170.7])

X = np.column_stack([protein, exercise])
y = (height > np.mean(height)).astype(int)

model = make_pipeline(StandardScaler(), LogisticRegression(C=1e6, max_iter=1000))
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=0)
scores = cross_val_score(model, X, y, cv=cv, scoring="accuracy")

print(f"Model Accuracy: {np.mean(scores)*100:.1f} ± {np.std(scores)*100:.1f}")





