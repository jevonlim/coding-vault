# import numpy as np
# from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix

# TP, FN, FP, TN = 8, 2, 3 ,7

# actual = np.array([1]*TP + [1]*FN + [0]*FP + [0]*TN)
# pred = np.array([1]*TP + [0]*FN + [1]*FP + [0]*TN)

# print(f"Confusion matrix: {confusion_matrix(actual, pred)}")
# print(f"Precision score: {precision_score(actual, pred)}")
# print(f"Rcall score: {recall_score(actual, pred)}")
# print(f"F1 score: {f1_score(actual, pred)}")

import numpy as np
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix

TP, FN, FP, TN = 0, 5, 0 ,95

actual = np.array([1]*TP + [1]*FN + [0]*FP + [0]*TN)
pred = np.array([1]*TP + [0]*FN + [1]*FP + [0]*TN)

print(f"Confusion matrix: {confusion_matrix(actual, pred)}")
print(f"Precision score: {precision_score(actual, pred)}")
print(f"Recall score: {recall_score(actual, pred)}")
print(f"F1 score: {f1_score(actual, pred)}")

