# Klasifikasi Email Spam dan Ham

Proyek final text mining untuk mengklasifikasikan email menjadi **spam** atau **ham (email normal)** menggunakan TF-IDF dan machine learning.

## Dataset

Dataset yang digunakan adalah [Spam Email Classification Dataset di Kaggle](https://www.kaggle.com/datasets/purusinghvi/email-spam-classification-dataset). Dataset gabungan ini berasal dari [2007 TREC Public Spam Corpus](https://plg.uwaterloo.ca/~gvcormac/treccorpus07/) dan [Enron-Spam Dataset](https://www2.aueb.gr/users/ion/data/enron-spam/).

Dataset tidak disimpan di repositori. Setelah mengunduh `combined_data.csv` dari Kaggle, unggah file tersebut langsung ke sesi Google Colab saat notebook meminta file. Label `1` berarti spam dan `0` berarti ham.

## Isi repositori

- `notebooks/email_spam_classification.ipynb` — notebook eksperimen dengan output hasil training dan ringkasan hasil.
- `models/spam_email_model.joblib` — pipeline TF-IDF dan Linear SVM untuk digunakan pada prototipe Streamlit.
- `requirements.txt` — pustaka Python yang digunakan untuk analisis dan aplikasi Streamlit.
- `.gitignore` — mengecualikan dataset dan file lokal yang tidak perlu dibagikan.

## Cara menjalankan notebook

1. Buka notebook di folder `notebooks/` menggunakan Google Colab.
2. Jalankan sel dari atas ke bawah.
3. Saat diminta, unggah `combined_data.csv`.
4. Notebook membersihkan data, menghapus duplikat, membagi data 80:20 secara stratified, lalu membandingkan Multinomial Naive Bayes, Logistic Regression, dan Linear SVM menggunakan TF-IDF.
5. Model dengan F1-score spam tertinggi disimpan dan dapat diunduh dari Colab.

Model hasil training yang digunakan untuk prototipe tersedia di `models/spam_email_model.joblib`.

## Hasil eksperimen

Setelah pembersihan dan deduplikasi, tersisa **83.373 email**. Hasil pada data uji:

| Model | Accuracy | Precision Spam | Recall Spam | F1-score Spam |
|---|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97,43% | 98,74% | 96,34% | 97,52% |
| Logistic Regression | 98,89% | 98,51% | 99,40% | 98,95% |
| **Linear SVM** | **99,25%** | **99,02%** | **99,56%** | **99,29%** |

Linear SVM menjadi model terbaik pada perbandingan ini dan disimpan sebagai pipeline TF-IDF plus classifier. Hasil ini berlaku untuk pembagian data uji dari dataset yang digunakan; belum mengukur performa pada email berbahasa Indonesia atau sumber email lain.

## Catatan bahasa

Dataset berisi email berbahasa Inggris dan telah mengalami pemrosesan awal. Model hasil training ditujukan untuk teks berbahasa Inggris.
