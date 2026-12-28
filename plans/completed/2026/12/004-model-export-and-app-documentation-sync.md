# Plan 004: Export Model Terlatih dan Sinkronisasi Aplikasi Streamlit & Dokumentasi

- **Status:** `Completed`
- **Plan ID:** `004`
- **Dependencies:** `003` (`003-advanced-evaluation-error-analysis-and-interpretability.md`)
- **Target Files:**
  - `notebooks/email_spam_classification.ipynb` (cell simpan/unduh model)
  - `models/spam_email_model.joblib` (jika model diperbarui setelah tuning)
  - `app.py` (konstanta `EVALUATION`, `CONFUSION_MATRICES`, dan deskripsi singkat jika angka berubah)
  - `README.md` (tabel hasil uji dan ringkasan metodologi)

---

## 1. Context & Objectives

### Latar Belakang
Aplikasi Streamlit [app.py](../app.py) memuat langsung file [models/spam_email_model.joblib](../models/spam_email_model.joblib) dan menampilkan angka evaluasi serta confusion matrix yang di-hardcode dari notebook:
- Kontrak model di [app.py:66](../app.py:66): `model.named_steps["tfidf"].transform(texts)` dan `model.predict(texts)`.
- Kontrak versi di [requirements.txt](../requirements.txt): `scikit-learn==1.6.1`, `joblib==1.6.0`, `streamlit==1.68.0`.
- Angka evaluasi di-hardcode di [app.py:42-52](../app.py:42-52) (`EVALUATION`, `CONFUSION_MATRICES`) dan [README.md:54-60](../README.md:54-60).

Jika notebook diperbarui dengan CV + Hyperparameter Tuning dan model terbaik di-export ulang, file `.joblib`, `app.py`, dan `README.md` harus disinkronkan agar tidak ada ketidaksesuaian angka saat dosen mengecek repo, notebook, dan demo web secara bersamaan.

### Tujuan
- Memastikan model yang di-export dari notebook dibuat dengan versi `scikit-learn==1.6.1` dan `joblib==1.6.0` (sesuai `requirements.txt` untuk deploy Streamlit Cloud).
- Menjaga kontrak pipeline (`named_steps["tfidf"]`) dan ukuran file `.joblib` tetap wajar.
- Menyinkronkan metrik evaluasi, confusion matrix, dan keterangan metodologi di `app.py` serta `README.md` sesuai hasil aktual notebook terbaru.

### Non-Goals
- Tidak mengubah desain visual/CSS Figma MailGuard ([styles.css](../styles.css)) atau menambah halaman baru di Streamlit kecuali diperlukan.

---

## 2. Technical Specification

### 2.1 Portabilitas Simpan & Unduh Model di Notebook
- Simpan `best_pipeline` ke path yang bekerja baik lokal (`../models/spam_email_model.joblib` saat dijalankan dari `notebooks/`, atau `./models/spam_email_model.joblib` dari root) maupun di Colab (`/content/spam_email_model.joblib`).
- Hanya jalankan `google.colab.files.download(...)` jika berjalan di lingkungan Colab.
- Cetak ukuran file `.joblib` dan lakukan verifikasi `joblib.load()` langsung di notebook.

### 2.2 Kompatibilitas Environment (`scikit-learn==1.6.1`)
- Pastikan eksekusi training & `joblib.dump()` dilakukan pada virtual environment Python yang memakai versi `scikit-learn==1.6.1` dan `joblib==1.6.0` (sesuai [requirements.txt](../requirements.txt)) agar tidak terjadi `InconsistentVersionWarning` atau error unpickle di Streamlit Cloud.

### 2.3 Sinkronisasi `app.py` dan `README.md`
- Perbarui `EVALUATION` dan `CONFUSION_MATRICES` di [app.py:42-52](../app.py:42-52) berdasarkan output evaluasi test set final dari Plan `003`.
- Perbarui teks konteks evaluasi singkat di `evaluation_page()` / `about_page()` jika diperlukan (mis. menyebutkan 5-fold Stratified CV & hyperparameter tuning, dan perbarui jumlah akhir data bila Opsi A di Plan `001` dipilih).
- Perbarui tabel **Hasil pada data uji** dan poin **Dataset dan metodologi** di [README.md:43-62](../README.md:43-62) agar 100% selaras dengan notebook dan `app.py`.

---

## 3. Checklist

- [x] Perbarui cell simpan/unduh model di notebook agar portabel (lokal & Colab) serta memverifikasi `joblib.load()`.
- [x] Pastikan model di-train dan di-export memakai `scikit-learn==1.6.1` & `joblib==1.6.0`.
- [x] Verifikasi kontrak `app.py`: `model.named_steps["tfidf"].transform(...)` dan `classify(...)` berjalan tanpa error.
- [x] Sinkronkan `EVALUATION`, `CONFUSION_MATRICES`, dan metadata jumlah data/metodologi di `app.py`.
- [x] Sinkronkan tabel metrik & metodologi di `README.md`.
- [x] Verifikasi sintaks `app.py` dan jalankan smoke test fungsi `classify()` pada `SAMPLE_EMAILS` + edge cases (`""`, teks tanpa kata di vocabulary).

---

## 4. Verification & Acceptance Criteria

- `python -m py_compile app.py` lolos tanpa error.
- Smoke test Python berhasil memanggil `load_model()` dan `classify()` untuk:
  - 3 contoh di `SAMPLE_EMAILS` (`Suspicious promotion` $\rightarrow$ `spam`, `Work email` $\rightarrow$ `ham`, `Personal email` $\rightarrow$ `ham`),
  - string kosong $\rightarrow$ `empty`,
  - string simbol/kata asing tak dikenal $\rightarrow$ `unknown`.
- Tidak ada `InconsistentVersionWarning` dari `scikit-learn` saat meload `models/spam_email_model.joblib`.
- Seluruh angka metrik & confusion matrix di notebook, `app.py`, dan `README.md` identik 100%.

---

## 5. Risks & Open Questions

1. **Apakah Ingin Mengganti Model Produksi di Repo (`models/spam_email_model.joblib`) atau Hanya Update Notebook?**
   - Jika demo Streamlit sudah live dan tidak ingin mengubah model/angka di web (mis. karena sudah masuk dokumen panduan/slide yang terlanjur dicetak), kita bisa menunda atau melewatkan overwrite `models/spam_email_model.joblib` dan `app.py`.
   - Jika ingin semuanya konsisten dari notebook $\rightarrow$ model $\rightarrow$ Streamlit app $\rightarrow$ laporan, jalankan Plan `004` penuh.
2. **Ukuran File `.joblib`:**
   - Cek apakah ukuran `models/spam_email_model.joblib` setelah tuning tetap di bawah batas normal GitHub (sebaiknya < 20 MB; saat ini perlu dicek perbandingannya sebelum di-commit).

---

## 6. Actual Verification Results (2026-12-28)

- **Model Export:** `models/spam_email_model.joblib` tersimpan dengan `compress=3` (ukuran **1,90 MB**, lebih ringan dari sebelumnya 2,38 MB), dibuat memakai `scikit-learn==1.6.1` & `joblib==1.6.0`, `memory=None`, steps `["tfidf", "classifier"]`.
- **Sinkronisasi:** `app.py` (`EVALUATION`, `CONFUSION_MATRICES`, ukuran dataset `83,370`, test set `16,674`, keterangan metodologi 5-fold CV & tuning), `README.md`, dan cell `Ringkasan Hasil` di notebook 100% selaras.
- **Verifikasi Otomatis:**
  - `.venv/bin/python -m py_compile app.py` → exit 0.
  - Smoke test `load_model()` & `classify()`: `Suspicious promotion -> spam`, `Work email -> ham`, `Personal email -> ham`, `Empty -> empty`, `Unknown -> unknown`, zero warnings.
  - Validasi JSON notebook: 35 cell, 0 error output.
