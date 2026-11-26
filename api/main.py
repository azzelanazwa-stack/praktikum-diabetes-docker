
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Membuat aplikasi FastAPI
app = FastAPI(
    title="API Prediksi Diabetes",
    description="API untuk memprediksi risiko diabetes menggunakan Random Forest",
    version="1.0"
)

# Memuat model
model = joblib.load("model.joblib")

# Urutan fitur sesuai data training
FEATURES = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]

# Struktur input data
class DataPasien(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

# Halaman utama
@app.get("/")
def home():
    return {"message": "API Prediksi Diabetes Berjalan"}

# Pemeriksaan kesehatan API
@app.get("/health")
def health():
    return {"status": "healthy"}

# Endpoint prediksi
@app.post("/predict")
def predict(data: DataPasien):
    input_data = pd.DataFrame(
        [data.model_dump()],
        columns=FEATURES
    )

    prediction = int(model.predict(input_data)[0])

    return {
        "prediction": prediction,
        "result": "Berpotensi Diabetes" if prediction == 1 else "Tidak Berpotensi Diabetes"
    }
