# Klasifikasi Email Spam dan Ham

Proyek final text mining untuk mengklasifikasikan email sebagai spam atau ham menggunakan TF-IDF dan algoritma machine learning.

## Dataset

Dataset: [Spam Email Classification Dataset — Kaggle](https://www.kaggle.com/datasets/purusinghvi/email-spam-classification-dataset)

File dataset tidak disertakan dalam repositori. Unduh dari Kaggle, lalu unggah ke sesi Google Colab untuk menjalankan notebook.

## Notebook

Buka `email_spam_classification.ipynb` di Google Colab dan jalankan sel dari atas ke bawah. Notebook meminta pengguna mengunggah `combined_data.csv`.

## Hasil eksperimen

Setelah pembersihan dan penghapusan duplikat, tersisa 83.373 email. Dari tiga model yang dibandingkan, Linear SVM memperoleh hasil terbaik pada data uji:

- Accuracy: 99,25%
- Precision Spam: 99,02%
- Recall Spam: 99,56%
- F1-score Spam: 99,29%
