# Plan 002: Stratified K-Fold Cross-Validation dan Hyperparameter Tuning

- **Status:** `Completed`
- **Plan ID:** `002`
- **Dependencies:** `001` (`001-eda-cleaning-and-feature-ablation.md`)
- **Target Files:**
  - `notebooks/email_spam_classification.ipynb`

---

## 1. Context & Objectives

### Latar Belakang
Ini adalah revisi utama yang diminta pada review sebelumnya:
- Notebook saat ini hanya melatih 3 model sekali pada 1 pembagian `train_test_split` (80:20) tanpa Cross-Validation.
- Seluruh parameter TF-IDF dan ketiga algoritma masih menggunakan nilai default/hardcoded tanpa pencarian hyperparameter sistematis.

### Tujuan
- Menambahkan **5-fold `StratifiedKFold` Cross-Validation** di dalam `Pipeline` pada `X_train` untuk seluruh algoritma baseline agar stabilitas performa terukur (`mean ± std`).
- Melakukan **Hyperparameter Tuning (`GridSearchCV`)** secara disiplin hanya pada `X_train` (bebas *data leakage* terhadap `X_test`) untuk ketiga algoritma: Multinomial Naive Bayes, Logistic Regression, dan Linear SVM.
- Menampilkan perbandingan **Baseline vs Tuned Model**, parameter terbaik (`best_params_`), waktu komputasi, serta indikasi overfitting/underfitting (perbandingan skor Train vs CV).

### Non-Goals
- Evaluasi mendalam pada held-out `X_test` (ROC-AUC, PR-AUC, error analysis, interpretabilitas) masuk ke Plan `003`.
- Export ulang model produksi dan sinkronisasi `app.py` masuk ke Plan `004`.

---

## 2. Technical Specification

### 2.1 Konfigurasi Cross-Validation
- Skema CV: `StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)` diterapkan **hanya pada `(X_train, y_train)`** (~66.698 email).
- Seluruh proses vektorisasi TF-IDF berada **di dalam `Pipeline`** sehingga IDF & vocabulary dihitung ulang pada setiap fold (zero data leakage).
- Metrik yang dihitung via `cross_validate`:
  - `accuracy`, `precision`, `recall`, `f1` (kelas positif `1` = Spam), plus `return_train_score=True` dan `fit_time`.
- Tampilkan tabel ringkasan baseline CV dengan format `mean ± std` untuk setiap metrik, beserta gap `Train F1 - Val F1` untuk analisis overfitting.

### 2.2 Ruang Pencarian Hyperparameter Tuning (`GridSearchCV`)
Gunakan metrik optimasi utama `scoring="f1"` (atau `refit="f1"` dengan multi-scoring `accuracy`, `precision`, `recall`, `f1`), `cv=skf` (5-fold Stratified), dan pembatasan worker yang aman untuk server shared:
- **Konkurensi aman:** `N_JOBS = int(os.environ.get("SKLEARN_N_JOBS", "2"))` (default `1` atau `2` saat eksekusi lokal di server ini, **bukan `n_jobs=-1`**) dengan `pre_dispatch="2*n_jobs"` agar CPU tidak jenuh dan RAM tidak meledak akibat duplikasi matriks TF-IDF.
- **Antrean beban mesin:** Eksekusi notebook (`nbconvert --execute` / script training) dijalankan lewat **`kheavy`** agar otomatis antre/bergantian saat mesin sedang sibuk.

1. **Multinomial Naive Bayes (`Pipeline([("tfidf", TfidfVectorizer(...)), ("classifier", MultinomialNB())])`):**
   - `tfidf__ngram_range`: `[(1, 1), (1, 2)]`
   - `tfidf__min_df`: `[2, 5]`
   - `tfidf__sublinear_tf`: `[True, False]`
   - `classifier__alpha`: `[0.05, 0.1, 0.5, 1.0]`
2. **Logistic Regression (`Pipeline([("tfidf", ...), ("classifier", LogisticRegression(max_iter=1000, random_state=42))])`):**
   - `tfidf__ngram_range`: `[(1, 1), (1, 2)]`
   - `tfidf__min_df`: `[2, 5]`
   - `tfidf__sublinear_tf`: `[True]`
   - `classifier__C`: `[0.5, 1.0, 5.0, 10.0]`
3. **Linear SVM (`Pipeline([("tfidf", ...), ("classifier", LinearSVC(random_state=42))])`):**
   - `tfidf__ngram_range`: `[(1, 1), (1, 2)]`
   - `tfidf__min_df`: `[2, 5]`
   - `tfidf__sublinear_tf`: `[True]`
   - `classifier__C`: `[0.1, 0.5, 1.0, 2.0, 5.0]`

> **Catatan kontrak pipeline:** Nama step TF-IDF **wajib tetap `"tfidf"`** agar 100% kompatibel dengan [app.py:66](../app.py:66) (`model.named_steps["tfidf"].transform(texts)`).

### 2.3 Output & Visualisasi Perbandingan
- Tabel **Baseline CV vs Tuned CV** untuk ketiga model (menampilkan `best_params_`, `CV F1 Baseline`, `CV F1 Tuned`, selisih peningkatan `Δ F1`, `Train F1`, dan durasi pencarian/training).
- Visualisasi grafik perbandingan skor CV antar model lengkap dengan *error bar* (± standar deviasi antar fold).
- Simpan `best_estimator_` untuk masing-masing algoritma dalam dictionary `tuned_models` untuk dipakai langsung di Plan `003`.

---

## 3. Checklist

- [x] Definisikan `StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)` pada data latih.
- [x] Jalankan evaluasi 5-fold CV (`cross_validate` dengan `return_train_score=True`) untuk ketiga pipeline baseline.
- [x] Tampilkan tabel baseline CV (`mean ± std`, `Train F1`, `Val F1`, `Gap`, `Fit Time`).
- [x] Implementasikan `GridSearchCV` (5-fold Stratified) untuk Multinomial NB, Logistic Regression, dan Linear SVM pada `X_train`.
- [x] Tampilkan `best_params_`, `best_score_`, dan tabel perbandingan **Baseline CV vs Tuned CV** untuk ketiga model.
- [x] Tambahkan visualisasi perbandingan F1 CV (dengan *error bar* std) untuk Baseline vs Tuned.
- [x] Pastikan `X_test` sama sekali tidak digunakan selama proses CV maupun tuning.
- [x] Jalankan seluruh cell dan dokumentasikan waktu eksekusi serta hasil aktualnya.

---

## 4. Verification & Acceptance Criteria

- Semua 3 model memiliki hasil 5-fold Stratified CV (`mean ± std`) yang terverifikasi.
- Semua 3 model melalui `GridSearchCV` dengan `best_estimator_` dan `best_params_` tercetak jelas.
- Tidak ada warning konvergensi pada `LogisticRegression` atau `LinearSVC` (jika ada, sesuaikan `max_iter` atau ruang `C`).
- `X_test` tetap murni *held-out* sampai tahap evaluasi final di Plan `003`.
- Setiap `best_estimator_` tetap memiliki step bernama `"tfidf"` dan `"classifier"`.

---

## 5. Risks & Open Questions

1. **Durasi Eksekusi GridSearchCV & Beban Shared Server (~66.700 Email):**
   - TF-IDF bigram pada 66 ribu teks memakan waktu ~2–5 detik per fit dan butuh RAM yang cukup besar jika diparalelkan terlalu banyak worker. Di server shared (6 CPU, ~5,9 GiB RAM), `n_jobs=-1` berisiko membuat CPU overload atau OOM.
   - **Mitigasi:**
     - Wajib jalankan eksekusi lokal melalui **`kheavy`** agar bergantian dengan proses berat lain.
     - Kunci `SKLEARN_N_JOBS=1` (atau maksimal `2` saat load rendah) dan gunakan `Pipeline(memory=...)` (temporary cache dir, dibersihkan setelah selesai) agar TF-IDF dengan parameter sama tidak dihitung berulang kali untuk setiap nilai `C`/`alpha`.
     - Tetap jaga `max_features=50000` supaya penggunaan RAM & ukuran model tetap ringan.
2. **Tuning `max_features` atau Dikunci di `50000`?**
   - Mengunci `max_features=50000` menjaga ukuran file `.joblib` tetap ringan untuk GitHub & Streamlit Cloud. Jika ingin ikut menguji `max_features` (`[30000, 50000, 100000]`), ukuran model bisa membengkak. *Konfirmasi ke user apakah `max_features` cukup tetap `50000` atau ikut di-tune.*

---

## 6. Actual Verification Results (2026-12-28)

- **Eksekusi Aman:** Dijalankan via `kheavy` dengan `SKLEARN_N_JOBS=2` dan loop 5-fold *in-memory* per fold (`tr_idx` saja untuk `TfidfVectorizer.fit_transform`) — **100% zero data leakage**, bebas overhead disk `joblib.Memory`.
- **5-Fold Stratified CV Baseline (`X_train` = 66.696 email):**
  - Linear SVM: CV F1 `0,9913 ± 0,0004` (Train `0,9994`, Gap `0,0081`)
  - Logistic Regression: CV F1 `0,9875 ± 0,0004` (Train `0,9918`, Gap `0,0043`)
  - Multinomial NB: CV F1 `0,9744 ± 0,0011` (Train `0,9773`, Gap `0,0029`)
- **5-Fold Stratified Grid Search Tuning (`min_df ∈ {2,5}`, `max_features ∈ {50k,100k}`, + `alpha`/`C`):**
  - **Linear SVM:** `0,9913` → **`0,9922 ± 0,0005`** (`Δ +0,0009`) | `min_df=5`, `max_features=100000`, `C=2.0`
  - **Logistic Regression:** `0,9875` → **`0,9906 ± 0,0006`** (`Δ +0,0031`) | `min_df=5`, `max_features=100000`, `C=10.0`
  - **Multinomial Naive Bayes:** `0,9744` → **`0,9763 ± 0,0013`** (`Δ +0,0020`) | `min_df=5`, `max_features=100000`, `alpha=0.1`
- Semua pipeline terbaik di-refit bersih (`memory=None`) dengan step `["tfidf", "classifier"]`.
