# Plan 001: EDA Teks Mendalam, Audit Data Cleaning, dan Ablasi Preprocessing/Fitur

- **Status:** `Completed`
- **Plan ID:** `001`
- **Dependencies:** Tidak ada
- **Target Files:**
  - `notebooks/email_spam_classification.ipynb`
- **Referensi Data:** `combined_data.csv` (83.448 baris awal; sudah tersedia di root proyek dan di-ignore git)

---

## 1. Context & Objectives

### Latar Belakang
Pada kondisi notebook saat ini:
1. Cell impor data hanya mendukung Google Colab (`google.colab.files.upload()`), sehingga gagal saat dijalankan di Jupyter/VS Code lokal.
2. Bagian EDA hanya menampilkan 1 grafik batang jumlah Spam vs Ham tanpa inspeksi karakteristik teks.
3. Hasil inspeksi awal terhadap `combined_data.csv` menemukan fakta penting yang belum didokumentasikan di notebook:
   - Terdapat **75 baris duplikat teks**, dan **3 teks di antaranya memiliki konflik label** (muncul sebagai `0` dan `1` sekaligus). Saat ini `drop_duplicates(subset=["text"])` diam-diam mengambil baris pertama (`keep="first"`).
   - Terdapat artefak pra-pemrosesan bawaan dataset Kaggle: token `escapenumber` muncul di **44.282 email (~53,1%)** dan `escapelong` di **12.909 email (~15,5%)**.
4. Ekstraksi fitur langsung memilih `TfidfVectorizer(max_features=50000, ngram_range=(1, 2), min_df=2, sublinear_tf=True)` tanpa justifikasi eksperimental (perbandingan BoW vs TF-IDF, unigram vs bigram, atau pengaruh *stopword removal*).

### Tujuan
- Membuat notebook portabel (bisa jalan lokal dengan `combined_data.csv` maupun di Google Colab).
- Memperkuat bagian **Data Cleaning** dan **EDA Teks** agar layak untuk laporan & presentasi FP Text Mining.
- Menyediakan bukti eksperimental singkat (**studi ablasi fitur**) di data latih untuk membenarkan pilihan representasi teks sebelum masuk ke tahap tuning.

### Non-Goals
- Belum melakukan hyperparameter tuning menyeluruh untuk seluruh algoritma (masuk Plan `002`).
- Belum mengubah `models/spam_email_model.joblib` maupun `app.py` (masuk Plan `004`).

---

## 2. Technical Specification

### 2.1 Portabilitas Input Dataset & Environment Info
- Ganti cell upload Colab menjadi helper deteksi otomatis:
  1. Cek path lokal: `combined_data.csv` atau `../combined_data.csv`.
  2. Jika tidak ditemukan dan berjalan di Google Colab (`'google.colab' in sys.modules`), jalankan `files.upload()`.
  3. Jika tetap tidak ditemukan, lempar `FileNotFoundError` yang jelas dengan tautan Kaggle.
- Tambahkan printout versi library (`python`, `pandas`, `scikit-learn`, `joblib`) di cell Import Library untuk reproduksibilitas.

### 2.2 Audit Data Cleaning & Konflik Label
- Catat secara eksplisit:
  - Jumlah nilai null / teks kosong / label tidak valid.
  - Jumlah duplikat teks identik (75 baris) dan jumlah teks duplikat dengan **konflik label** (3 teks).
  - Tampilkan keputusan penanganan konflik label (misalnya: buang seluruh baris teks yang berkonflik labelnya dengan `drop_duplicates(subset=["text"], keep=False)` sebelum deduplikasi duplikat identik, atau dokumentasikan alasan jika tetap mempertahankan skema lama agar jumlah data tetap `83.373` persis dengan laporan sebelumnya).

### 2.3 EDA Teks Mendalam
Tambahkan sub-bagian EDA dengan tabel ringkasan dan visualisasi `matplotlib`:
1. **Distribusi Panjang Email (Spam vs Ham):**
   - Statistik deskriptif jumlah kata (`word_count`) dan jumlah karakter (`char_count`): min, median, mean, Q3, p95, max per kelas.
   - Histogram / boxplot distribusi panjang kata (dibatasi mis. persentil ke-99 agar tidak terdistorsi outlier ekstrem).
2. **Top 15–20 Kata / Bigram Paling Sering Muncul per Kelas:**
   - Plot horizontal bar chart side-by-side untuk kelas **Ham** dan **Spam** (dengan *stopword* bahasa Inggris disaring khusus untuk visualisasi agar kata informatif terlihat jelas).
3. **Audit Artefak Dataset (`escapenumber`, `escapelong`):**
   - Hitung persentase kemunculan `escapenumber` dan `escapelong` pada Spam vs Ham.
   - Tambahkan narasi Markdown mengenai risiko *domain shift* (email dunia nyata memakai angka/URL asli, bukan token `escapenumber`), sekaligus menjelaskan keterbatasan generalisasi secara akademis.

### 2.4 Studi Ablasi Representasi Fitur (di `X_train` saja)
- Menggunakan 1 model baseline cepat (mis. `LinearSVC(random_state=42)`) dengan 5-fold `StratifiedKFold` pada `X_train` (bukan `X_test`) untuk membandingkan konfigurasi berikut dalam 1 tabel ringkas:
  1. `CountVectorizer` (Bag-of-Words, unigram `(1,1)`)
  2. `TfidfVectorizer` (unigram `(1,1)`)
  3. `TfidfVectorizer` (unigram + bigram `(1,2)`, `sublinear_tf=True`)
  4. `TfidfVectorizer` (`ngram_range=(1,2)`, `stop_words="english"`)
- Laporkan `CV F1 (Spam) mean ± std` dan `CV Accuracy` untuk tiap varian sebagai justifikasi ilmiah mengapa TF-IDF `(1, 2)` dipilih.

---

## 3. Checklist

- [x] Perbarui cell impor dataset agar mendukung fallback otomatis lokal (`combined_data.csv` / `../combined_data.csv`) dan Google Colab.
- [x] Tambahkan pencatatan versi `python`, `pandas`, `scikit-learn`, dan `joblib` di cell Import Library.
- [x] Tambahkan audit konflik label pada teks duplikat di bagian Data Cleaning dan dokumentasikan penanganannya.
- [x] Tambahkan EDA distribusi panjang email (kata & karakter) Spam vs Ham beserta visualisasi.
- [x] Tambahkan visualisasi Top kata/n-gram per kelas (Ham vs Spam).
- [x] Tambahkan audit dan catatan Markdown terkait token artefak `escapenumber` & `escapelong` serta implikasi *domain shift*.
- [x] Tambahkan eksperimen ablasi fitur (BoW vs TF-IDF, unigram vs bigram, dengan/tanpa stopwords) pada `X_train` menggunakan CV.
- [x] Jalankan ulang seluruh cell terdampak dan pastikan semua grafik & tabel tampil bersih tanpa error.

---

## 4. Verification & Acceptance Criteria

- Notebook berjalan dari atas sampai bagian split & ablasi di lingkungan lokal tanpa error `ModuleNotFoundError: google.colab`.
- Seluruh eksperimen ablasi hanya menyentuh `X_train` (tidak ada kebocoran dari `X_test`).
- Output EDA menampilkan angka statistik yang konsisten dengan dataset (`83.448` baris awal, `44.282` email mengandung `escapenumber`, `12.909` mengandung `escapelong`, `3` konflik label).
- Tabel ablasi menampilkan perbandingan minimal 4 skenario representasi fitur lengkap dengan skor `mean ± std`.

---

## 5. Risks & Open Questions

1. **Kebijakan 3 Teks Berkonflik Label:**
   - **Opsi A (Direkomendasikan secara metodologi):** Hapus seluruh 3 teks berkonflik label (`keep=False`), sehingga jumlah akhir menjadi `83.370` (bukan `83.373`). Ini lebih bersih secara ilmiah, tetapi sedikit mengubah jumlah dataset di `app.py` / `README.md`.
   - **Opsi B (Kompatibel ketat dengan angka lama):** Laporkan keberadaan 3 konflik tersebut di output audit, lalu tetap pakai `drop_duplicates(subset=["text"])` agar jumlah akhir tetap `83.373`.
   - *Pertanyaan ke user:* Pilih Opsi A atau Opsi B?
2. **Lingkungan Python Lokal (`scikit-learn`) & Batas Resource (`kheavy`):**
   - `kpy` saat ini belum memiliki `scikit-learn`, sedangkan `requirements.txt` mengunci `scikit-learn==1.6.1` dan `joblib==1.6.0`. Sebelum eksekusi notebook lokal, perlu menyiapkan `.venv` sesuai `requirements.txt` (plus `matplotlib`, `ipykernel`/`nbconvert`) melalui **`kheavy`**.
   - Eksekusi ablasi CV di notebook dibatasi (`N_JOBS = int(os.environ.get("SKLEARN_N_JOBS", "2"))`, tidak memakai `n_jobs=-1`) dan dijalankan via `kheavy` agar tidak membebani server shared.

---

## 6. Actual Verification Results (2026-12-28)

- **Environment:** `.venv` dengan Python 3.12.3, `pandas==3.1.2`, `scikit-learn==1.6.1`, `joblib==1.6.0` (dibangun via `kheavy`).
- **Data Cleaning & Audit:** `83.448` baris awal → 0 null/kosong/invalid, **3 teks unik berkonflik label dihapus bersih (6 baris, `keep=False`)**, **72 duplikat identik dihapus** → **83.370 email bersih** (39.535 Ham / 47,42%, 43.835 Spam / 52,58%), 0 konflik tersisa.
- **EDA Teks:**
  - Median panjang kata: Ham `200` kata (mean `365,1`, max `101.984`) vs Spam `122` kata (mean `208,9`, max `25.393`).
  - Audit artefak: `escapenumber` muncul di **44.275 email (53,11%)**; `escapelong` di **12.903 email (15,48%)**.
- **Studi Ablasi Fitur (5-fold Stratified CV pada `X_train` = 66.696 email, zero leakage):**
  1. `TF-IDF (1,2), sublinear TF`: CV F1 **0,9913 ± 0,0004**, Acc **0,9909** (Terbaik)
  2. `TF-IDF (1,2), sublinear TF + stopwords`: CV F1 `0,9909 ± 0,0005`, Acc `0,9904`
  3. `TF-IDF (1,1), sublinear TF`: CV F1 `0,9903 ± 0,0005`, Acc `0,9898`
  4. `TF-IDF (1,1), linear TF`: CV F1 `0,9898 ± 0,0006`, Acc `0,9892`
  5. `BoW — CountVectorizer (1,1)`: CV F1 `0,9841 ± 0,0007`, Acc `0,9833`
