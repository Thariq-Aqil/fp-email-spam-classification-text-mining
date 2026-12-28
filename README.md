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
- Jumlah setelah pembersihan, penghapusan 3 teks berkonflik label (6 baris), dan penghapusan 72 duplikat identik: **83.370 email** (39.535 ham dan 43.835 spam).
- Label: `1` = spam; `0` = ham / normal.
- Pembagian data: 80% latih (66.696 email) dan 20% uji *held-out* (16.674 email) dengan stratifikasi sebelum seluruh eksperimen pemodelan (*zero data leakage*).
- Fitur: TF-IDF dengan unigram dan bigram (`sublinear_tf=True`), dipilih melalui studi ablasi 5-fold CV pada data latih; hyperparameter terbaik hasil tuning: `max_features=100.000`, `min_df=5`.
- Validasi & Tuning: 5-fold `StratifiedKFold` Cross-Validation dan Grid Search khusus pada data latih untuk Multinomial Naive Bayes (`alpha=0.1`), Logistic Regression (`C=10.0`), dan Linear SVM (`C=2.0`).

### Hasil pada data uji (16.674 email held-out)

| Model | Accuracy | Precision Spam | Recall Spam | F1-score Spam | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97,56% | 99,13% | 96,20% | 97,64% | 0,9982 | 0,9979 |
| Logistic Regression | 99,18% | 98,90% | 99,54% | 99,22% | 0,9992 | 0,9992 |
| **Linear SVM** | **99,42%** | **99,22%** | **99,68%** | **99,45%** | **0,9993** | **0,9992** |

Linear SVM (`C=2.0`, TF-IDF `(1, 2)`, `min_df=5`, `max_features=100.000`) dipakai oleh aplikasi. LinearSVC tidak menghasilkan probabilitas, sehingga aplikasi tidak menampilkan confidence score.

## Format CSV untuk klasifikasi massal

CSV harus menyertakan satu kolom teks, misalnya `text`, `email`, atau `message`. Setiap baris berisi satu email. Kolom `label` boleh disertakan, tetapi aplikasi tidak memerlukannya untuk membuat prediksi. Batas ukuran berkas adalah 20 MB.

## Keterbatasan

Dataset berisi email berbahasa Inggris yang telah mengalami pemrosesan awal. Model ditujukan untuk email berbahasa Inggris. Hasil untuk Bahasa Indonesia atau sumber email lain belum dievaluasi.

## Anggota Kelompok

- Muhammad Razan Thariq Aqil (5052241025)
- Juan Glori (5052241031)
- Muhammad Kafanal Kafi (5052241039)
