# 🛡️ MailGuard: Klasifikasi Email Spam

Aplikasi Streamlit untuk mengklasifikasikan email berbahasa Inggris sebagai **Spam** atau **Ham / Normal** menggunakan TF-IDF dan Linear SVM.

**[🚀 Coba aplikasi](https://fp-email-spam-classification-text-mining-mbyshhxo6jkvneihwvacv.streamlit.app/)** · **[📖 Panduan penggunaan](PANDUAN_PENGGUNAAN.md)** · **[📦 Unduh dataset](https://github.com/Thariq-Aqil/fp-email-spam-classification-text-mining/releases/download/dataset-v1/combined_data.csv)** · **[🎨 Desain Figma](https://relink-mind-37566131.figma.site/)**

## Daftar isi

- [Fitur](#fitur)
- [Hasil](#hasil)
- [Dataset](#dataset)
- [Metodologi](#metodologi)
- [Menjalankan secara lokal](#menjalankan-secara-lokal)
- [Struktur proyek](#struktur-proyek)
- [Keterbatasan](#keterbatasan)
- [Anggota kelompok](#anggota-kelompok)

## Fitur

- **Satu email:** tempel teks atau pilih contoh email.
- **Banyak email:** unggah CSV, lalu unduh hasilnya sebagai CSV.
- **Evaluasi model:** metrik tiga model, confusion matrix, dan grafik F1-score.
- **Informasi proyek:** dataset, label, representasi teks, dan bahasa yang didukung.

### Format CSV

| Ketentuan | Keterangan |
|---|---|
| Kolom teks | Wajib, misalnya `text`, `email`, atau `message` |
| Isi | Satu email per baris |
| Kolom `label` | Opsional, tidak dipakai untuk prediksi |
| Ukuran maksimum | 20 MB |

## Hasil

Diuji pada **16.674 email** yang tidak dipakai saat pelatihan.

| Model | Accuracy | Precision Spam | Recall Spam | F1 Spam | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97,56% | 99,13% | 96,20% | 97,64% | 0,9982 | 0,9979 |
| Logistic Regression | 99,18% | 98,90% | 99,54% | 99,22% | 0,9992 | 0,9992 |
| **Linear SVM** ✅ | **99,42%** | **99,22%** | **99,68%** | **99,45%** | **0,9993** | **0,9992** |

Linear SVM dipakai oleh aplikasi. Model ini tidak menghasilkan probabilitas, sehingga aplikasi tidak menampilkan *confidence score*.

## Dataset

Sumber: [Spam Email Classification Dataset, Kaggle](https://www.kaggle.com/datasets/purusinghvi/email-spam-classification-dataset).
Label: `1` = spam, `0` = ham / normal.

| Tahap | Jumlah |
|---|---:|
| Data awal | 83.448 |
| Teks berkonflik label dihapus (3 teks) | 6 baris |
| Duplikat identik dihapus | 72 baris |
| **Data akhir** | **83.370** |
| Ham / Spam | 39.535 / 43.835 |

### Mengunduh dataset

Dataset tidak disimpan di dalam repo karena ukurannya besar.

1. Unduh [combined_data.csv](https://github.com/Thariq-Aqil/fp-email-spam-classification-text-mining/releases/download/dataset-v1/combined_data.csv).
2. Taruh di folder utama proyek (sejajar dengan `app.py`).
3. Jalankan `notebooks/email_spam_classification.ipynb`.

## Metodologi

1. **Pembagian data:** 80% latih (66.696) dan 20% uji (16.674), *stratified*, dilakukan sebelum eksperimen pemodelan.
2. **Fitur:** TF-IDF unigram dan bigram (`sublinear_tf=True`), dipilih lewat studi ablasi 5-fold CV.
3. **Validasi dan tuning:** 5-fold `StratifiedKFold` dan Grid Search, hanya pada data latih.
4. **Evaluasi:** data uji dipakai untuk penilaian akhir.

| Model | CV F1 sebelum tuning | CV F1 sesudah tuning | Parameter terbaik |
|---|---:|---:|---|
| Multinomial Naive Bayes | 97,44% | 97,63% | `alpha=0.1` |
| Logistic Regression | 98,75% | 99,06% | `C=10` |
| Linear SVM | 99,13% | 99,22% | `C=2` |

Ketiga model hasil tuning memakai `ngram_range=(1, 2)`, `min_df=5`, dan `max_features=100.000`.

## Menjalankan secara lokal

Persyaratan: Python 3.10–3.13. Jalankan di PowerShell dari folder proyek:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Model terlatih sudah disertakan, jadi dataset tidak diperlukan untuk menjalankan aplikasi.

## Struktur proyek

```text
├── .streamlit/config.toml
├── models/spam_email_model.joblib
├── notebooks/email_spam_classification.ipynb
├── plans/                  # catatan rencana eksperimen
├── app.py                  # aplikasi Streamlit
├── icons.py
├── styles.css
├── requirements.txt
├── PANDUAN_PENGGUNAAN.md
└── README.md
```

## Keterbatasan

Dataset berisi email berbahasa Inggris yang sudah mengalami pemrosesan awal. Performa pada Bahasa Indonesia atau sumber email lain belum dievaluasi.

## Anggota kelompok

| Nama | NRP |
|---|---|
| Muhammad Razan Thariq Aqil | 5052241025 |
| Juan Glori | 5052241031 |
| Muhammad Kafanal Kafi | 5052241039 |
