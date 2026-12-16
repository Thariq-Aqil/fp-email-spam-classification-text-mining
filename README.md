# MailGuard - Klasifikasi Email Spam

Aplikasi Streamlit untuk mengklasifikasikan email berbahasa Inggris sebagai **Spam** atau **Ham / Normal**. Tampilan aplikasi mengikuti desain desktop MailGuard di [Figma](https://relink-mind-37566131.figma.site/).

**Coba aplikasi:** [MailGuard - Email Spam Classifier](https://fp-email-spam-classification-text-mining-mbyshhxo6jkvneihwvacv.streamlit.app/)

**Panduan penggunaan prototipe:** [PANDUAN_PENGGUNAAN.md](PANDUAN_PENGGUNAAN.md)

## Menjalankan aplikasi

Persyaratan: Python 3.10–3.13. Jalankan perintah berikut dari folder proyek di PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Model terlatih disertakan di `models/spam_email_model.joblib`. Notebook eksperimen ada di `notebooks/email_spam_classification.ipynb`. File dataset tidak disertakan. Unduh dari tautan Kaggle di bawah lalu unggah saat menjalankan notebook.

## Struktur proyek

```text
.streamlit/config.toml
app.py
icons.py
styles.css
PANDUAN_PENGGUNAAN.md
models/spam_email_model.joblib
notebooks/email_spam_classification.ipynb
requirements.txt
```

## Fitur

- Klasifikasi satu email melalui input teks atau contoh email.
- Klasifikasi banyak email dari CSV. Kolom teks wajib, kolom label opsional. Hasil dapat diunduh kembali sebagai CSV.
- Halaman evaluasi dengan perbandingan metrik tiga model, confusion matrix yang dapat dipilih untuk tiap model, dan grafik F1-score spam.
- Halaman informasi proyek yang memuat dataset, jumlah data akhir, label, representasi teks, dan bahasa yang didukung.

## Dataset dan metodologi

- Sumber: [Spam Email Classification Dataset — Kaggle](https://www.kaggle.com/datasets/purusinghvi/email-spam-classification-dataset/data).
- Jumlah setelah pembersihan dan penghapusan duplikat: **83.373 email**.
- Label: `1` = spam; `0` = ham / normal.
- Fitur: TF-IDF dengan unigram dan bigram.
- Algoritma yang dibandingkan: Multinomial Naive Bayes, Logistic Regression, dan Linear SVM.
- Pembagian data: 80% latih dan 20% uji dengan stratifikasi.

### Hasil pada data uji

| Model | Accuracy | Precision Spam | Recall Spam | F1-score Spam |
|---|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97,43% | 98,74% | 96,34% | 97,52% |
| Logistic Regression | 98,89% | 98,51% | 99,40% | 98,95% |
| **Linear SVM** | **99,25%** | **99,02%** | **99,56%** | **99,29%** |

Linear SVM dipakai oleh aplikasi. LinearSVC tidak menghasilkan probabilitas, sehingga aplikasi tidak menampilkan confidence score.

## Format CSV untuk klasifikasi massal

CSV harus menyertakan satu kolom teks, misalnya `text`, `email`, atau `message`. Setiap baris berisi satu email. Kolom `label` boleh disertakan, tetapi aplikasi tidak memerlukannya untuk membuat prediksi. Batas ukuran berkas adalah 20 MB.

## Keterbatasan

Dataset berisi email berbahasa Inggris yang telah mengalami pemrosesan awal. Model ditujukan untuk email berbahasa Inggris. Hasil untuk Bahasa Indonesia atau sumber email lain belum dievaluasi.

## Anggota Kelompok

- Muhammad Razan Thariq Aqil (5052241025)
- Juan Glori (5052241031)
- Muhammad Kafanal Kafi (5052241039)
