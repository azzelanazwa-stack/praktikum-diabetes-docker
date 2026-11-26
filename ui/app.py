
import streamlit as st
import requests
import os

# Konfigurasi halaman
st.set_page_config(
    page_title="Azel - Prediksi Diabetes",
    page_icon="🌸",
    layout="wide"
)

# Alamat API: lokal atau Docker Compose
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# CSS Pink Aesthetic
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe4ec, #fff7fa);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

.hero {
    background: linear-gradient(120deg, #e75480, #f58aaa, #f7b6c9);
    padding: 35px;
    border-radius: 24px;
    text-align: center;
    color: white;
    box-shadow: 0 8px 25px rgba(231,84,128,0.2);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: white;
    font-size: 16px;
}

.section-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #f8c5d5;
    box-shadow: 0 5px 18px rgba(220,100,140,0.10);
    margin-bottom: 20px;
}

h2, h3 {
    color: #c44570 !important;
}

label {
    color: #9f3f63 !important;
    font-weight: 600 !important;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(100deg, #e75480, #f28eae);
    color: white;
    border: none;
    border-radius: 12px;
    height: 3em;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #d94373;
    color: white;
    border: none;
}

.result-card {
    background: white;
    border: 2px solid #f2a6bf;
    padding: 28px;
    border-radius: 20px;
    text-align: center;
    margin-top: 20px;
    box-shadow: 0 5px 20px rgba(220,100,140,0.12);
}

.footer {
    text-align: center;
    color: #b45b7b;
    padding: 20px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🌸 Azzel</h1>
    <p>Diabetes Prediction System</p>
    <p>Kenali risiko diabetes melalui analisis data kesehatan</p>
</div>
""", unsafe_allow_html=True)

# Informasi
st.markdown("""
<div class="section-card">
    <h3>💗 Selamat Datang!</h3>
    Masukkan informasi kesehatan pada formulir berikut untuk mendapatkan
    hasil prediksi berdasarkan model Machine Learning Random Forest.
</div>
""", unsafe_allow_html=True)

# Form input
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("🩺 Formulir Data Kesehatan")

with st.form("form_prediksi"):

    col1, col2 = st.columns(2)

    with col1:
        pregnancies = st.number_input(
            "Jumlah Kehamilan",
            min_value=0,
            max_value=20,
            value=2
        )

        glucose = st.number_input(
            "Kadar Glukosa",
            min_value=0.0,
            value=120.0
        )

        blood_pressure = st.number_input(
            "Tekanan Darah",
            min_value=0.0,
            value=70.0
        )

        skin_thickness = st.number_input(
            "Ketebalan Kulit",
            min_value=0.0,
            value=20.0
        )

    with col2:
        insulin = st.number_input(
            "Kadar Insulin",
            min_value=0.0,
            value=80.0
        )

        bmi = st.number_input(
            "BMI",
            min_value=0.0,
            value=25.0
        )

        diabetes_pedigree = st.number_input(
            "Diabetes Pedigree Function",
            min_value=0.0,
            value=0.5
        )

        age = st.number_input(
            "Usia",
            min_value=1,
            max_value=120,
            value=30
        )

    submit = st.form_submit_button("🌷 PREDIKSI SEKARANG")

st.markdown('</div>', unsafe_allow_html=True)

# Proses prediksi
if submit:

    data = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": diabetes_pedigree,
        "Age": age
    }

    try:
        with st.spinner("Sedang menganalisis data..."):
            response = requests.post(
                f"{API_URL}/predict",
                json=data,
                timeout=15
            )
            response.raise_for_status()
            hasil = response.json()

        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.subheader("🌸 Hasil Prediksi")

        if hasil["prediction"] == 1:
            st.error("💗 Berpotensi Diabetes")
            st.write("Model memprediksi data termasuk kelas 1.")
        else:
            st.success("🌷 Tidak Berpotensi Diabetes")
            st.write("Model memprediksi data termasuk kelas 0.")

        st.write(f"Kode prediksi: **{hasil['prediction']}**")
        st.markdown('</div>', unsafe_allow_html=True)

    except requests.exceptions.RequestException as e:
        st.error(f"Gagal menghubungi API: {e}")

# Footer
st.markdown("""
<div class="footer">
    🌸 azel | Diabetes Prediction System<br>
    Powered by Machine Learning - Random Forest<br>
    Hasil prediksi bukan pengganti diagnosis tenaga medis.
</div>
""", unsafe_allow_html=True)
