# Aplikasi Prediksi Diabetes Menggunakan Docker dan Machine Learning

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi aplikasi prediksi diabetes menggunakan algoritma Random Forest. Aplikasi dibangun dengan Python, FastAPI, dan Streamlit, kemudian dijalankan menggunakan Docker dan Docker Compose.

Aplikasi memiliki tampilan antarmuka PinkCare yang memungkinkan pengguna memasukkan data kesehatan untuk memperoleh hasil prediksi dari model Machine Learning.

## 2. Teknologi yang Digunakan

- Python 3.13
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- FastAPI
- Streamlit
- Docker
- Docker Compose

## 3. Struktur Folder

```text
praktikum_diabetes_cloudcomputing/
│
├── api/
│   ├── Dockerfile
│   ├── main.py
│   ├── model.joblib
│   └── requirements.txt
│
├── ui/
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
│
├── penyakit_diabetes.csv
├── train.py
├── compose.yaml
└── README.md
```

## 4. Tahapan Implementasi

1. Menyiapkan dataset penyakit diabetes.
2. Melakukan preprocessing data.
3. Melatih model menggunakan algoritma Random Forest.
4. Menyimpan model ke dalam file `model.joblib`.
5. Membuat API prediksi menggunakan FastAPI.
6. Membuat antarmuka aplikasi menggunakan Streamlit.
7. Membuat Dockerfile untuk API dan UI.
8. Membangun Docker Image.
9. Menggabungkan API dan UI menggunakan Docker Compose.
10. Melakukan pengujian aplikasi.

## 5. Cara Menjalankan Aplikasi

Pastikan Docker Desktop sudah berjalan.

Jalankan perintah berikut dari folder utama proyek:

```bash
docker compose up --build
```

Akses aplikasi melalui alamat berikut:

- **Aplikasi PinkCare:** http://localhost:8501
- **Swagger API:** http://localhost:8000/docs

Untuk menghentikan aplikasi, tekan `Ctrl + C`, kemudian jalankan:

```bash
docker compose down
```

## 6. Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | / | Halaman utama API |
| GET | /health | Memeriksa status API |
| POST | /predict | Melakukan prediksi diabetes |

## 7. Pengujian

Pengujian dilakukan melalui Swagger UI dan aplikasi Streamlit. API berhasil menerima data kesehatan dan memberikan hasil prediksi. Aplikasi Streamlit juga berhasil terhubung dengan API melalui jaringan Docker Compose.

## 8. Kesimpulan

Implementasi ini berhasil mengintegrasikan model Machine Learning dengan FastAPI dan Streamlit serta menjalankannya menggunakan Docker Compose. Dengan demikian, aplikasi prediksi dapat dijalankan melalui dua layanan yang saling terhubung.

**Catatan:** Hasil prediksi merupakan keluaran model Machine Learning untuk keperluan pembelajaran dan bukan diagnosis medis.