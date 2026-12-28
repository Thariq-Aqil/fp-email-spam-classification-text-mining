# Master Plan Index — FP Text Mining (MailGuard)

Daftar rencana pengembangan bertahap untuk melengkapi notebook eksperimen [notebooks/email_spam_classification.ipynb](../notebooks/email_spam_classification.ipynb) dan menjaga sinkronisasi dengan aplikasi [app.py](../app.py) sesuai standar Final Project Text Mining.

---

## Ringkasan Status

### In Progress
_Tidak ada plan yang sedang berjalan._

### Pending Approval
_Tidak ada plan yang menunggu persetujuan._

### Blocked
_Tidak ada plan yang terblokir._

### Completed
| ID | Plan | Fokus Utama | Status | Arsip |
| :--- | :--- | :--- | :--- | :--- |
| `001` | EDA, Audit Cleaning & Ablasi Fitur | Portabilitas data, hapus bersih 3 konflik label (`83.370` data), EDA panjang/kata/artefak `escapenumber`, ablasi BoW vs TF-IDF | `Completed` | [completed/2026/12/001-eda-cleaning-and-feature-ablation.md](completed/2026/12/001-eda-cleaning-and-feature-ablation.md) |
| `002` | Stratified CV & Hyperparameter Tuning | 5-fold `StratifiedKFold` anti-leakage + tuning `min_df`, `max_features`, `alpha`/`C` pada `X_train` via `kheavy` | `Completed` | [completed/2026/12/002-cross-validation-and-hyperparameter-tuning.md](completed/2026/12/002-cross-validation-and-hyperparameter-tuning.md) |
| `003` | Evaluasi Lanjutan, Error Analysis & Interpretabilitas | ROC-AUC (`0,9993`), PR-AUC (`0,9992`), Error Analysis (69 FP / 28 FN), Top fitur `coef_`, & Sanity Check | `Completed` | [completed/2026/12/003-advanced-evaluation-error-analysis-and-interpretability.md](completed/2026/12/003-advanced-evaluation-error-analysis-and-interpretability.md) |
| `004` | Export Model & Sinkronisasi App/Dokumentasi | Export `models/spam_email_model.joblib` (1,90 MB, sklearn 1.6.1), sinkronisasi `app.py`, `README.md`, & smoke test | `Completed` | [completed/2026/12/004-model-export-and-app-documentation-sync.md](completed/2026/12/004-model-export-and-app-documentation-sync.md) |

---

## Kebijakan Eksekusi Aman di Shared Server (`kheavy`)

Seluruh pekerjaan berat pada eksekusi `001`–`004` (instalasi `.venv` dan eksekusi notebook penuh) telah dijalankan melalui `kheavy` dengan pembatasan worker (`SKLEARN_N_JOBS=2`, `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`) serta evaluasi fold *in-memory* tanpa overhead disk cache.
