# =====================================================
# Assignment 16
# Adult Income Prediction
# =====================================================

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score

# -----------------------------------------
# Load Dataset
# -----------------------------------------
df = pd.read_csv("adult.csv")

df.columns = df.columns.str.strip()

print(df.head())

# =====================================================
# m. Data Cleaning
# =====================================================

df.replace("?", np.nan, inplace=True)

df.dropna(inplace=True)

df.drop_duplicates(inplace=True)

# =====================================================
# n. Outlier Removal
# =====================================================

Q1 = df.quantile(0.25, numeric_only=True)
Q3 = df.quantile(0.75, numeric_only=True)

IQR = Q3 - Q1

df = df[
    ~((df.select_dtypes(include=np.number) <
       (Q1 - 1.5 * IQR)) |
      (df.select_dtypes(include=np.number) >
       (Q3 + 1.5 * IQR))).any(axis=1)
]

# =====================================================
# o. Data Transformation
# =====================================================

encoder = LabelEncoder()

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = encoder.fit_transform(df[col])

X = df.drop("income", axis=1)
y = df["income"]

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
# p. Logistic Regression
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