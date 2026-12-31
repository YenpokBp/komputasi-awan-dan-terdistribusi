# Jurnal Proses — Tugas 14

## Hasil scan Gitleaks

Kami memindai seluruh riwayat commit (101 commit) dan menemukan 2 temuan,
keduanya terdeteksi sebagai Stripe access token. Laporan lengkapnya ada di
`bukti/gitleaks-report.json`, dengan nilai kunci yang sudah disensor (`--redact`).

1. **`bad_app.py` (Tugas 13), baris 16, commit `5bdf092`**
   Ini kunci contoh yang memang sengaja ditaruh di sana untuk bahan latihan,
   jadi bukan kunci asli.

2. **`gitleaks-report.json` (Tugas 14), baris 10, commit `6bc9491`**
   Temuan ini muncul karena laporan scan yang lama ter-commit tanpa disensor,
   sehingga kunci dari temuan pertama ikut tersalin ke dalamnya.

Dari temuan kedua, kami belajar bahwa laporan scan juga bisa membocorkan rahasia. Laporan terbaru sudah disensor, tetapi nilai lamanya masih tersimpan di riwayat Git. Karena hanya kunci latihan, riwayatnya kami biarkan. Kalau itu kunci asli, kuncinya harus segera dicabut dan diganti.

## Kendala setup GitHub Secrets/Actions
- **Memastikan secret tidak masuk ke repositori:** Kami perlu membedakan file template konfigurasi dengan file konfigurasi asli. Solusinya adalah menggunakan `.env.example` sebagai template dan memasukkan `.env` ke dalam `.gitignore`.
- **Memahami hasil scan Gitleaks:** Hasil scan tidak hanya menunjukkan file yang sedang ada, tetapi juga temuan dari riwayat commit. Karena itu, secret yang sudah dihapus dari file saat ini masih dapat terdeteksi pada commit sebelumnya.
- **Laporan scan juga perlu diamankan:** Temuan kedua menunjukkan bahwa file laporan dapat menyalin informasi sensitif dari hasil scan sebelumnya. Kami menggunakan laporan yang sudah disensor agar nilai secret tidak ditampilkan.
- **Memastikan secret tidak tercetak di log:** Kami memeriksa log workflow dan melihat nilai environment variable ditampilkan sebagai `***`. Workflow juga menampilkan informasi non-rahasia untuk memastikan proses berjalan.

Dari proses ini, kami memahami bahwa menghapus secret dari source code saja belum cukup. Jika secret asli pernah terunggah, secret tersebut perlu dicabut atau dirotasi. Selain itu, penggunaan GitHub Secrets, `.gitignore`, Gitleaks, dan pembatasan hak akses perlu diterapkan secara konsisten.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 31/12/2026 | ChatGPT | Jelaskan pembagian tanggung jawab penyedia cloud dan pengguna pada kasus access key yang terunggah ke GitHub publik. | AI menyarankan pemisahan tanggung jawab infrastruktur dan layanan keamanan cloud dari tanggung jawab pengelolaan kredensial oleh developer. | Menggunakan ide tersebut sebagai kerangka, lalu menghubungkannya dengan temuan secret pada riwayat commit repository. |
| 31/12/2026 | ChatGPT | Mengapa file `.env` perlu dimasukkan ke `.gitignore`, dan apa fungsi `.env.example`? | AI menjelaskan bahwa `.env` menyimpan konfigurasi sensitif, sedangkan `.env.example` dapat menjadi template tanpa nilai rahasia. | Memeriksa file `.gitignore` dan `.env.example` yang tersedia, kemudian menjelaskan fungsi masing-masing berdasarkan isi proyek. |
| 31/12/2026 | ChatGPT | Apa itu prinsip least privilege dalam IAM? Berikan contoh penerapannya pada access key aplikasi. | AI menyarankan pemberian izin minimum sesuai fungsi aplikasi, misalnya izin baca saja jika aplikasi hanya membutuhkan pembacaan data. | Mengembangkan penjelasan dan contoh ke dalam tabel perbandingan akses penuh dengan akses minimum. |
| 31/12/2026 | ChatGPT | Apa yang dapat disimpulkan dari hasil scan Gitleaks yang menemukan secret pada dua commit berbeda? | AI menyarankan untuk memeriksa file, baris, dan commit asal serta memperhatikan kemungkinan secret tersalin ke laporan scan. | Membaca `gitleaks-report.json`, kemudian mencatat dua temuan dan penyebabnya pada jurnal. |
| 31/12/2026 | ChatGPT | Bagaimana menjelaskan hasil pengujian GitHub Secrets berdasarkan screenshot log workflow? | AI menyarankan untuk memeriksa status workflow, penggunaan environment variable, dan apakah nilai secret tampil sebagai plaintext atau dimasking. | Mencocokkan saran dengan screenshot `workflow-log.png` dan `secret-settings.png`, lalu menuliskan hasil praktik sesuai bukti. |
