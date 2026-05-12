# =====================================================
# Assignment 15
# Breast Cancer Prediction
# =====================================================

import pandas as pd
import numpy as np

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score

# -----------------------------------------
# Load Dataset
# -----------------------------------------
cancer = load_breast_cancer()

df = pd.DataFrame(
    cancer.data,
    columns=cancer.feature_names
)

df['target'] = cancer.target

print(df.head())

# =====================================================
# i. Data Cleaning
# =====================================================

df.dropna(inplace=True)

df.drop_duplicates(inplace=True)

# =====================================================
# j. Outlier Removal
# =====================================================

Q1 = df.quantile(0.25)
Q3 = df.quantile(0.75)

IQR = Q3 - Q1

df = df[
    ~((df < (Q1 - 1.5 * IQR)) |
      (df > (Q3 + 1.5 * IQR))).any(axis=1)
]

# =====================================================
# k. Data Transformation
# =====================================================

X = df.drop("target", axis=1)
y = df["target"]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# =====================================================
# Train Test Split
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

# =====================================================
# l. Logistic Regression
# =====================================================

lr_model = LogisticRegression()

lr_model.fit(X_train, y_train)

lr_pred = lr_model.predict(X_test)

lr_accuracy = accuracy_score(y_test, lr_pred)

print("\nLogistic Regression Accuracy:")
print(lr_accuracy)

# =====================================================
# Naive Bayes
# =====================================================

nb_model = GaussianNB()

nb_model.fit(X_train, y_train)

nb_pred = nb_model.predict(X_test)

nb_accuracy = accuracy_score(y_test, nb_pred)

print("\nNaive Bayes Accuracy:")
print(nb_accuracy)