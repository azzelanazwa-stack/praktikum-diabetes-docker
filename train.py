
import pandas as pd
import numpy as np
import sklearn
import joblib

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Membaca dataset
print("=== MEMBACA DATASET ===")

data = pd.read_csv("penyakit_diabetes.csv")

print("Ukuran dataset:", data.shape)
print("\nLima data pertama:")
print(data.head())

# 2. Memisahkan fitur dan target
print("\n=== PEMISAHAN DATA ===")

X = data.drop("Outcome", axis=1)
y = data["Outcome"]

print("Jumlah fitur:", X.shape[1])
print("Jumlah target:", y.shape[0])

# 3. Mengubah nilai 0 yang tidak valid menjadi NaN
kolom_nol = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for kolom in kolom_nol:
    X[kolom] = X[kolom].replace(0, np.nan)

# 4. Membagi data training dan testing
print("\n=== PEMBAGIAN DATA ===")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Data training:", X_train.shape)
print("Data testing:", X_test.shape)

# 5. Membuat pipeline dan model Random Forest
print("\n=== PELATIHAN MODEL ===")

model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

model.fit(X_train, y_train)

print("Model berhasil dilatih!")

# 6. Evaluasi model
print("\n=== EVALUASI MODEL ===")

y_pred = model.predict(X_test)

print("Akurasi:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 7. Menyimpan model
print("\n=== MENYIMPAN MODEL ===")

joblib.dump(model, "api/model.joblib")

print("Model berhasil disimpan di api/model.joblib")

# 8. Informasi versi library
print("\nVersi scikit-learn:", sklearn.__version__)
