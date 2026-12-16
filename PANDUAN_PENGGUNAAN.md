# Panduan Penggunaan MailGuard

MailGuard adalah prototipe berbasis Streamlit untuk mengklasifikasikan email berbahasa Inggris menjadi **Spam** atau **Ham / Normal**. Aplikasi menggunakan model Linear SVM yang dilatih pada dataset email proyek.

**Aplikasi:** [Buka MailGuard](https://fp-email-spam-classification-text-mining-mbyshhxo6jkvneihwvacv.streamlit.app/)

## 1. Klasifikasi satu email

1. Buka MailGuard melalui tautan di atas.
2. Pilih menu **Email Classification** dan tab **Single Email**.
3. Tempel isi email berbahasa Inggris pada kotak **Email Content**. Jika tersedia, sertakan subjek dan isi pesan.
4. Klik **Check Email**.
5. Baca hasil **Spam** atau **Ham / Normal** yang ditampilkan.

Klik **Clear Text** untuk menghapus isi kotak dan memulai prediksi baru. Model Linear SVM tidak memberikan probabilitas kelas, sehingga aplikasi menampilkan label prediksi tanpa skor confidence.

## 2. Klasifikasi beberapa email melalui CSV

1. Pilih tab **Upload Dataset**.
2. Siapkan berkas berformat `.csv` dengan satu email pada setiap baris dan satu kolom yang berisi teks email.
3. Gunakan nama kolom seperti `text`, `email`, `message`, `body`, atau `content`. Jika nama kolom berbeda, pilih kolom yang tepat pada menu **Email text column**.
4. Jika baris pertama berisi nama kolom, pastikan **First row contains column names** tercentang. Jika tidak ada header, hilangkan centangnya.
5. Periksa pratinjau, lalu klik **Check All Emails**.
6. Lihat ringkasan jumlah email spam, ham, dan email yang dilewati. Gunakan tombol halaman untuk melihat hasil lainnya.
7. Klik **Download Results as CSV** untuk mengunduh hasil klasifikasi.

Tombol **Download Sample CSV** dapat digunakan untuk mengunduh contoh format. Ukuran berkas maksimum adalah 20 MB. Jika isi email mengandung koma, tanda kutip, atau baris baru, pastikan teks tersebut diformat sebagai satu sel CSV dengan tanda kutip.

## 3. Melihat evaluasi model

Pilih menu **Model Evaluation** untuk melihat metrik pada data uji, confusion matrix untuk Multinomial Naive Bayes, Logistic Regression, dan Linear SVM, serta perbandingan F1-score spam. Linear SVM adalah model dengan F1-score spam tertinggi pada pengujian proyek ini.

Metrik dan confusion matrix di halaman ini merupakan hasil evaluasi pada test set proyek, bukan hasil evaluasi ulang atas berkas yang diunggah.

## 4. Batasan dan catatan

- Model ditujukan untuk email berbahasa Inggris. Performa pada email berbahasa Indonesia belum dievaluasi.
- Hasil merupakan prediksi model dan tidak menjamin bahwa sebuah email pasti spam atau ham.
- Aplikasi hanya menganalisis teks yang diberikan; aplikasi tidak memeriksa lampiran atau tautan dalam email.
- CSV yang diunggah diproses oleh aplikasi dan tidak disimpan sebagai dataset permanen.

## 5. Source code

Source code aplikasi tersedia di [repositori GitHub proyek](https://github.com/Thariq-Aqil/fp-email-spam-classification-text-mining).
