# Plan 003: Evaluasi Lanjutan (ROC/PR-AUC), Error Analysis, Interpretabilitas, dan Sanity Check

- **Status:** `Completed`
- **Plan ID:** `003`
- **Dependencies:** `002` (`002-cross-validation-and-hyperparameter-tuning.md`)
- **Target Files:**
  - `notebooks/email_spam_classification.ipynb`

---

## 1. Context & Objectives

### Latar Belakang
Setelah CV dan tuning selesai di Plan `002`, bagian evaluasi pada notebook saat ini baru mencakup tabel 4 metrik + classification report + confusion matrix. Untuk level **FP Text Mining mahasiswa**, masih ada 4 elemen penting yang hampir selalu menjadi bahan pertanyaan saat presentasi/sidang:
1. Evaluasi berbasis threshold-independen (**ROC-AUC** dan **Precision-Recall AUC**).
2. Visualisasi pembanding performa antar model dan analisis *overfitting* (Train vs CV vs Test).
3. **Error Analysis** (melihat langsung email apa yang salah diprediksi sebagai False Positive dan False Negative).
4. **Interpretabilitas model** (kata/bigram apa yang sebenarnya membuat model memutuskan Spam vs Ham) + **Sanity Check** pada email dunia nyata.

### Tujuan
- Mengevaluasi ketiga `tuned_models` sekali saja pada held-out `X_test` (20%) secara menyeluruh.
- Menyajikan kurva ROC dan Precision-Recall untuk membandingkan ketiga model.
- Menampilkan analisis kesalahan (FP & FN) beserta diskusi *trade-off* Precision vs Recall di kasus filter email spam.
- Menampilkan fitur terpenting (top kata/bigram Spam & Ham) serta uji inferensi pada beberapa contoh email baru.

### Non-Goals
- Perubahan kode aplikasi Streamlit (`app.py`) dan `README.md` ditangani terpisah di Plan `004`.

---

## 2. Technical Specification

### 2.1 Evaluasi Final pada Held-Out Test Set (`X_test`)
- Evaluasi `tuned_models` pada `(X_test, y_test)` untuk seluruh 3 model:
  - Metrik: `Accuracy`, `Precision (Spam)`, `Recall (Spam)`, `F1-score (Spam)`, `ROC-AUC`, `PR-AUC (Average Precision)`, serta waktu inferensi (`predict_time`).
  - Perbandingan **Train vs CV vs Test F1** dalam 1 tabel untuk menunjukkan tidak terjadi overfitting berlebihan.
  - Grafik batang terkelompok (*grouped bar chart*) perbandingan 4 metrik utama antar model.
  - Classification report & Confusion Matrix (tetap dipertahankan seperti struktur notebook lama).

### 2.2 Kurva ROC dan Precision-Recall
- Ambil skor kontinu tiap model pada `X_test`:
  - `MultinomialNB` & `LogisticRegression`: `model.predict_proba(X_test)[:, 1]`
  - `LinearSVC`: `model.decision_function(X_test)`
- Plot 2 grafik berdampingan (`1x2 subplot`):
  1. **ROC Curve** untuk 3 model + nilai AUC di legenda.
  2. **Precision-Recall Curve** untuk 3 model + nilai AP (Average Precision) di legenda.

### 2.3 Error Analysis (Model Terbaik)
- Ambil prediksi model terbaik pada `X_test` dan pisahkan:
  - **False Positives (FP):** Aktual `Ham (0)`, Prediksi `Spam (1)` — kasus paling kritis di email karena email penting masuk folder spam.
  - **False Negatives (FN):** Aktual `Spam (1)`, Prediksi `Ham (0)` — spam lolos ke inbox.
- Tampilkan jumlah FP & FN, lalu tampilkan tabel berisi **5–10 contoh teks (dipotong rapi mis. 200 karakter pertama)** beserta panjang kata dan skor `decision_function` untuk masing-masing FP dan FN.
- Tambahkan sel Markdown analisis singkat penyebab kesalahan (mis. email promosi/newsletter legal yang bahasanya mirip spam, email sangat pendek, atau kata kunci ambigu).

### 2.4 Interpretabilitas Fitur (Feature Importance)
- Dari model terbaik (`LinearSVC` atau `LogisticRegression`), ekstrak bobot `classifier.coef_[0]` dan nama fitur dari `tfidf.get_feature_names_out()`:
  - **Top 15–20 fitur dengan bobot positif tertinggi** $\rightarrow$ indikator terkuat **Spam**.
  - **Top 15–20 fitur dengan bobot negatif terendah** $\rightarrow$ indikator terkuat **Ham / Normal**.
- Plot horizontal diverging bar chart agar sangat mudah dimasukkan ke slide presentasi & laporan FP.

### 2.5 Uji Inferensi / Sanity Check (Email Baru)
- Buat daftar 6–8 contoh email uji sintetis/nyata yang representatif (tidak ada di dataset):
  - Spam promosi hadiah dengan angka asli (`$5,000`, `100% free`), phishing rekening bank, obat/iklan massal.
  - Ham email rapat kerja, email personal, notifikasi transaksi resmi/pendek, serta 1 kasus *edge case* (teks sangat pendek / ambigu / teks bahasa Indonesia untuk menunjukkan batasan model secara jujur).
- Jalankan `best_pipeline.predict()` dan tampilkan tabel `Teks | Prediksi | Skor Decision` untuk verifikasi kualitas sebelum export.

---

## 3. Checklist

- [x] Tambahkan evaluasi final 3 `tuned_models` di `X_test` (Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, Inference Time).
- [x] Tambahkan tabel perbandingan Train vs CV vs Test F1 (cek overfitting) dan grouped bar chart perbandingan model.
- [x] Tambahkan plot ROC Curve & Precision-Recall Curve untuk ketiga model.
- [x] Pertahankan Classification Report dan Confusion Matrix untuk ketiga model.
- [x] Tambahkan bagian Error Analysis: hitung & tampilkan sampel False Positive dan False Negative dari model terbaik + narasi *trade-off* FP vs FN.
- [x] Tambahkan bagian Interpretabilitas: grafik Top 15–20 kata/bigram penentu Spam vs Ham dari bobot model terbaik.
- [x] Tambahkan bagian Uji Inferensi (Sanity Check) dengan contoh email nyata & edge cases.
- [x] Perbarui cell **Ringkasan Hasil** di akhir notebook agar merangkum seluruh temuan baru (EDA, ablasi, CV, tuning, ROC/PR-AUC, error analysis, dan batasan *domain shift*).

---

## 4. Verification & Acceptance Criteria

- Seluruh 3 kurva ROC dan PR-AUC ter-render dengan skor valid (`0.0`–`1.0`) tanpa error atribut (`decision_function` vs `predict_proba`).
- Jumlah sampel FP dan FN yang ditampilkan cocok 100% dengan sel off-diagonal pada Confusion Matrix model terbaik.
- Grafik Top fitur Spam vs Ham terbaca jelas (tidak bertumpuk labelnya).
- Cell Sanity Check menghasilkan prediksi masuk akal pada email spam promosi vs email kerja/personal berbahasa Inggris.
- Seluruh angka pada cell **Ringkasan Hasil** sama persis dengan output eksekusi aktual.

---

## 5. Risks & Open Questions

1. **Teks Error Analysis Mengandung Konten Spam Sensitif:**
   - Dataset email spam (Enron/TREC/SpamAssassin gabungan) sering mengandung kata-kata farmasi/dewasa/promosi agresif. Saat menampilkan sampel FP/FN di notebook yang akan dikumpulkan/dipresentasikan, sebaiknya tampilkan potongan aman atau beri catatan seleksi sampel yang layak tampil di laporan.
2. **Kebutuhan `CalibratedClassifierCV`?**
   - Saat ini `LinearSVC` tidak mengeluarkan probabilitas, dan [app.py](../app.py) serta [README.md:62](../README.md:62) secara eksplisit menyatakan aplikasi tidak menampilkan *confidence score*. Apakah tetap memakai `LinearSVC` murni (konsisten dengan UI MailGuard saat ini), atau ingin sekalian mencoba kalibrasi probabilitas hanya di notebook?

---

## 6. Actual Verification Results (2026-12-28)

- **Evaluasi Final Held-Out Test Set (`X_test` = 16.674 email; 7.907 Ham, 8.767 Spam):**
  - **Linear SVM (Terbaik):** Accuracy `99,42%`, Precision Spam `99,22%`, Recall Spam `99,68%`, F1 Spam `99,45%`, ROC-AUC `0,9993`, PR-AUC `0,9992`, CM `[[7838, 69], [28, 8739]]`, Gap Train–Test F1 `0,0053`.
  - **Logistic Regression:** Accuracy `99,18%`, Precision Spam `98,90%`, Recall Spam `99,54%`, F1 Spam `99,22%`, ROC-AUC `0,9992`, PR-AUC `0,9992`, CM `[[7810, 97], [40, 8727]]`.
  - **Multinomial NB:** Accuracy `97,56%`, Precision Spam `99,13%`, Recall Spam `96,20%`, F1 Spam `97,64%`, ROC-AUC `0,9982`, PR-AUC `0,9979`, CM `[[7833, 74], [333, 8434]]`.
- **Error Analysis (Linear SVM):** 69 FP & 28 FN (cocok 100% dengan Confusion Matrix); salah satu sampel FP terkuat adalah iklan obat *viagra* yang berlabel Ham pada dataset sumber (*noisy ground-truth label*).
- **Interpretabilitas (`coef_`):** Top Ham (`enron`, `wrote`, `vince`, `thanks`, `louise`, `debian`, `attached`) vs Top Spam (`2004`, `2005`, `your`, `freebsd`, `http`, `software`, `remove`, `escapenumber`).
- **Sanity Check:** 6/6 email uji berbahasa Inggris (3 Spam termasuk angka asli `$5,000`, 3 Ham) terklasifikasi benar; 1 contoh Bahasa Indonesia menunjukkan keterbatasan *out-of-domain* (`nnz=6`).
