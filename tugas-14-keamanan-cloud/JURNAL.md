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
- ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
