# Jurnal Proses — Tugas 14

## Hasil scan Gitleaks
- Temuan (jika ada) dan bagaimana ditindaklanjuti: Total **94 commit** yang dipindai, Gitleaks menemukan **1 temuan (*leak*)** berupa `PAYMENT_API_KEY` (rule `stripe-access-token`) pada file `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16 (commit `5bdf092f9d6d7fc84410907a34d7786e34d24132`, tanggal `2026-07-16`).
- Tindak Lanjut: Kredensial tersebut merupakan *dummy key* yang memang sengaja dibuat sebagai bahan latihan pada Tugas 13 (`bad_app.py`), bukan kredensial produksi asli sehingga tidak memerlukan pencabutan (*revoke*) pada layanan nyata. Temuan ini tetap didokumentasikan dan laporan lengkapnya disimpan di `bukti/gitleaks-report.json`. 

## Kendala setup GitHub Secrets/Actions
- ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
