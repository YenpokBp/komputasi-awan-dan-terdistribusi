# Jurnal Proses — Tugas 13

## Proses audit
- **Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang:**
  Pada pemeriksaan awal, kelompok menemukan bahwa `bad_app.py` masih menyimpan konfigurasi database dan API key secara langsung di dalam source code. Selain itu, terdapat path log absolut yang mengarah ke direktori komputer developer. Ketiga hal tersebut menjadi temuan utama pada Factor III (Config).

  Setelah dilakukan pemeriksaan dan diskusi ulang berdasarkan tiga faktor yang diminta, kelompok juga menemukan masalah pada Factor II (Dependencies), yaitu library `requests` sudah digunakan melalui `import requests`, tetapi belum dideklarasikan pada file dependency dalam kondisi awal. Untuk Factor I (Codebase), kelompok menyimpulkan bahwa tidak ada pelanggaran langsung yang terlihat dari isi file aplikasi. Namun, penggunaan satu repository version control tetap perlu diterapkan agar perubahan kode dapat dilacak dan digunakan pada berbagai lingkungan deployment.

## Proses perbaikan
- **Kendala saat membuat `fixed_app.py`:**
  Kendala utama adalah menentukan cara memisahkan konfigurasi aplikasi dari source code tanpa mengubah alur fungsi utamanya. Kelompok perlu memastikan bahwa informasi seperti database URL, API key, dan endpoint payment gateway dapat dibaca dari environment variable.

  Selain itu, kelompok perlu menyesuaikan mekanisme pencatatan log. Pada versi awal, log ditulis ke path absolut yang hanya sesuai dengan komputer tertentu. Pada versi perbaikan, pencatatan log diarahkan ke `stdout` menggunakan modul `logging` agar lebih fleksibel ketika aplikasi dijalankan di lingkungan berbeda.

  Kendala lainnya adalah memastikan dependency tercatat secara eksplisit. Kelompok kemudian menggunakan `requirements.txt` dengan versi package yang dikunci sehingga instalasi dependency dapat dilakukan secara lebih konsisten.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|31/12/2026|ChatGPT|Apa saja prinsip Twelve-Factor App yang relevan untuk aplikasi SaaS sederhana?|AI menjelaskan prinsip-prinsip Twelve-Factor App dan pentingnya konfigurasi aplikasi yang fleksibel|Mempelajari prinsip yang berkaitan dengan tugas, kemudian memilih faktor yang sesuai dengan kondisi aplikasi.|
| 31/12/2026 | ChatGPT | Apa risiko jika dependency aplikasi Python tidak dicatat dalam requirements.txt? | AI menyarankan agar seluruh library eksternal dicatat supaya aplikasi dapat dijalankan secara konsisten di lingkungan berbeda. | Menggunakan ide tersebut untuk mengidentifikasi dependency yang belum tercantum dan mempertimbangkan penambahannya ke requirements.txt. |
