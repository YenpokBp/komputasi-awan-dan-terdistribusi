# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: Kelompok kami memilih skenario Backup Otomatis Terjadwal karena pencadangan data penting perlu dilakukan secara rutin agar memiliki salinan apabila terjadi kehilangan atau kerusakan data. Kami menggunakan cron untuk mengatur jadwal backup dan rsync untuk menyalin file dari folder sumber ke folder tujuan. Untuk simulasi, backup dijalankan setiap satu menit agar hasilnya lebih mudah diamati.

## Penjelasan fungsi provision.sh
- `set -euo pipefail`: Mengatur penanganan kesalahan agar script tidak terus berjalan ketika terjadi masalah.
- Variabel konfigurasi: Menentukan lokasi log, folder sumber, dan folder backup.
- Fungsi `log()`: Mencatat aktivitas provisioning beserta waktunya.
- `mkdir -p` dan `echo`: Membuat direktori serta file dummy perusahaan.
- `service cron start`: Menjalankan layanan cron.
- `CRON_JOB` dan `crontab`: Mengatur jadwal backup otomatis menggunakan rsync.
- `tail -f /dev/null`: Menjaga container tetap berjalan agar cron tetap aktif.

## Eksperimen penghapusan baris
- Baris yang diuji: `service cron start`.
- Hasil pengujian: Jika baris tersebut dihapus, layanan cron tidak dijalankan sehingga proses backup otomatis tidak dapat berjalan sesuai jadwal. Meskipun cron job masih dapat didaftarkan, backup baru tidak akan terbentuk karena service cron tidak aktif.
- Kesimpulan: Baris ini penting karena berfungsi untuk menjalankan layanan cron. Tanpa layanan tersebut, penjadwalan backup menggunakan rsync tidak dapat berjalan secara otomatis.
  
## Kendala saat build/run
- ...

## Bukti otomasi berjalan
- - **SS01:** Menunjukkan Docker image berhasil dibangun.
- **SS02:** Menunjukkan container berhasil dijalankan.
- **SS03:** Menunjukkan proses provisioning dan konfigurasi cron berhasil.
- **SS04:** Menunjukkan folder hasil backup berhasil dibuat.
- **SS05:** Menunjukkan file backup beserta isinya berhasil diperiksa.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 29 November 2026 | ChatGPT | Meminta bantuan memahami instruksi dan memeriksa kesesuaian implementasi Tugas 11 dengan ketentuan dosen.| Memberikan arahan mengenai komponen yang perlu diperiksa, seperti Dockerfile, provision.sh, bukti otomasi, dan analisis IaaS. | Kelompok memeriksa kembali implementasi dan mencocokkan hasilnya dengan instruksi tugas. |
