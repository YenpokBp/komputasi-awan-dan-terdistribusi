# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Analisis Kelompok Kita Tugas 12 (Pekan 12) — Implementasi PaaS (Studi Kasus FoodGo)

## 1. Pengerjaan Kelompok
**Cece (Developer & Local Tester):** Melengkapi kode `TODO` pada `app/app.py` (endpoint `/` dan `/health`), melakukan pengujian lokal menggunakan `venv`, serta melakukan *push* kode ke repositori GitHub
**Yendy (Cloud & Deployment Engineer):** Melakukan *deploy* aplikasi ke platform PaaS (Render / PythonAnywhere), memverifikasi URL publik, dan mengambil *screenshot* halaman `/` serta `/health`
**Zaki (Technical Writer & Analyst):** Menyusun dokumentasi dan analisis wajib pada file `README.md`.

## 2. Link Aplikasi yang Aktif & Screenshot Diakses dari Browser
* **Platform PaaS:** Render (`Web Service` Free Tier)
* **Link Aplikasi Aktif (`/`):** `[TODO Orang 2: masukkan URL publik aktif, mis. https://foodgo-paas.onrender.com]`
* **Link Endpoint Health (`/health`):** `[TODO Orang 2: masukkan URL health check, mis. https://foodgo-paas.onrender.com/health]`

## 3. Tabel Perbandingan Tanggung Jawab Kelompok vs Platform (*Shared Responsibility Model*)
Dalam komputasi awan, pengelolaan infrastruktur dan keamanan dibagi antara pengguna dan penyedia layanan berdasarkan model ***Shared Responsibility*** (yang akan dibahas lebih mendalam pada Tugas 14).

Berbeda dengan penerapan **IaaS** pada Tugas 11 di mana kelompok harus mengurus instalasi sistem operasi, *security patching*, konfigurasi web server (Nginx/Apache), pengaturan port/firewall, hingga sertifikat SSL secara mandiri—pada model **PaaS** sebagian besar lapisan tersebut dialihkan kepada penyedia platform:

| Komponen / Lapisan Sistem | Tanggung Jawab Kelompok (Developer) | Tanggung Jawab Platform PaaS | Penjelasan & Perbandingan dengan IaaS (Tugas 11) |
| :--- | :---: | :---: | :--- |
| **Kode Aplikasi (`app/app.py`)** | **Ya** | Tidak | Kelompok menulis logika bisnis, routing `/`, dan endpoint `/health`. |
| **Daftar Dependensi (`requirements.txt`)** | **Ya** | Otomatis saat *build* | Kelompok menentukan paket (`flask`, `gunicorn`), platform yang menginstalnya secara otomatis. |
| **Data Aplikasi & Variabel Lingkungan (`ENV`)** | **Ya** | Disediakan fasilitasnya | Kelompok mengatur konfigurasi aplikasi; platform menyuntikkan variabel `PORT` secara otomatis. |
| **Runtime Bahasa (`Python 3` & `pip`)** | Tidak | **Ya** | Tidak perlu instalasi Python/venv manual seperti di IaaS; runtime dikelola & diperbarui platform. |
| **Web Server / WSGI & Reverse Proxy** | Tidak | **Ya** | Tidak perlu instalasi dan konfigurasi Nginx/Apache manual untuk meneruskan trafik ke Gunicorn. |
| **Konfigurasi Port & Firewall Jaringan** | Tidak | **Ya** | Tidak perlu membuka port manual (`ufw` / *Security Group*); trafik otomatis diarahkan ke aplikasi. |
| **Sertifikat TLS/HTTPS Otomatis** | Tidak | **Ya** | Domain publik langsung mendukung HTTPS tanpa konfigurasi Certbot/Let's Encrypt manual. |
| **Sistem Operasi (OS) & *Security Patching*** | Tidak | **Ya** | Tidak perlu menjalankan `apt update/upgrade` atau menambal celah keamanan kernel OS. |
| **Virtualisasi, Penyimpanan & Hardware Fisik** | Tidak | **Ya** | Server fisik, jaringan pusat data, dan lapisan virtualisasi dikelola penuh oleh penyedia PaaS. |

## 4. Analisis Kebutuhan Library Sistem Operasi Khusus & Pemilihan IaaS / Kontainer Custom

### Apa yang terjadi jika aplikasi membutuhkan library sistem operasi khusus yang tidak didukung PaaS?
Pada layanan PaaS standar berbasis *managed runtime* (seperti Render Python native atau PythonAnywhere), pengembang berjalan di lingkungan terisolasi tanpa hak akses `root` dan tidak dapat menjalankan manajer paket sistem operasi (`apt-get`, `yum`, atau `apk`)

Apabila aplikasi Python memerlukan pustaka tingkat sistem operasi yang spesifik—misalnya *driver* perangkat keras khusus, pustaka C/C++ biner (`.so`), atau *codec* multimedia non-standar yang belum terpasang pada *image* bawaan platform—maka:
1. **Proses *Build* Gagal:** Saat platform menjalankan `pip install -r requirements.txt`, kompilasi paket yang bergantung pada *header* atau *library* OS tersebut akan berhenti dengan pesan galat (seperti `fatal error: ... No such file or directory`)
2. **Aplikasi Mengalami *Crash* saat Berjalan (*Runtime Error*):** Jika pustaka dipanggil secara dinamis ketika endpoint diakses, aplikasi akan langsung berhenti dengan galat seperti `OSError: cannot open shared object file` atau `ImportError`

## 5. Kapan IaaS atau Kontainer Custom (Tugas 11) Lebih Tepat Dibanding PaaS?
Pendekatan **IaaS** (mengelola VM sendiri) atau **Kontainer Custom menggunakan Docker** seperti pada Tugas 11 lebih tepat dipilih dibandingkan PaaS standar dalam kondisi berikut:
1. **Ketergantungan pada Paket atau *Driver* OS Spesifik:** Aplikasi membutuhkan instalasi pustaka tingkat sistem, *driver* khusus, atau versi biner tertentu yang hanya dapat dipasang melalui perintah `apt-get install` di dalam VM atau `Dockerfile`
2. **Kebutuhan Kustomisasi Web Server & Jaringan Tingkat Lanjut:** Sistem memerlukan pengaturan *reverse proxy* yang kompleks (misalnya aturan *caching* Nginx khusus, pembatasan *rate-limit* kustom, atau protokol komunikasi non-HTTP/TCP mentah)
3. **Beban Kerja Latar Belakang (*Background Worker*) Berat & Terjadwal:** Aplikasi menjalankan pemrosesan komputasi jangka panjang, *cron job* tingkat sistem, atau pemrosesan berbasis GPU khusus yang melampaui batasan eksekusi *web service* PaaS standar
4. **Isolasi Penuh & Kepatuhan Keamanan (*Compliance*):** Kebijakan keamanan mewajibkan isolasi mesin virtual tersendiri (*dedicated VM*), akses penuh ke audit log sistem operasi, atau konfigurasi jaringan privat yang tidak tersedia pada PaaS *multi-tenant*

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
