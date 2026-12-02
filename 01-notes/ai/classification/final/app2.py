import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score

hours    = np.array([4, 10, 7, 15, 12, 3, 18, 9, 6, 14, 20, 5, 11, 8, 16, 2, 13, 17, 7, 10])   # study hours per week
sessions = np.array([2, 5, 3, 6, 4, 1, 7, 3, 4, 5, 6, 2, 6, 2, 4, 2, 3, 5, 5, 4])              # learning sessions per week
score    = np.array([55, 70, 63, 83, 78, 47, 91, 68, 58, 80, 94, 59, 74, 60, 84, 51, 72, 88, 67, 73])  # exam score (0-100)

X = np.column_stack([hours, sessions])
y = (score > 70).astype(int)

model = make_pipeline(StandardScaler(), LogisticRegression(C=1e6, max_iter=1000))
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=0)
scores = cross_val_score(model, X, y, cv=cv, scoring="accuracy")

print(f"Test Accuracy Score: {np.mean(scores)*100:.1f} ± {np.std(scores)*100:.1f}")
