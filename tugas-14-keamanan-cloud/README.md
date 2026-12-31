# Tugas 14 (Pekan 14) — Keamanan Cloud

**Materi terkait:** Shared Responsibility Model, Identity & Access Management (IAM).

## Studi Kasus

Terjadi kebocoran data karena *access key* cloud (kredensial API) **ter-commit ke repositori GitHub publik**. Ini salah satu insiden keamanan cloud paling umum — bot pemindai otomatis di internet menemukan kredensial semacam ini **dalam hitungan menit** setelah ter-push ke repo publik.

## Tugas Kelompok

### Bagian 1 — Scan Repositori Sendiri (Wajib, Gratis, Cukup Laptop)

Gunakan **[Gitleaks](https://github.com/gitleaks/gitleaks)** (tool open-source gratis, jalan sepenuhnya lokal, tidak mengirim data kalian ke server manapun) untuk memindai **seluruh riwayat commit** repo fork kalian, mencari kredensial yang mungkin pernah ter-commit (termasuk dari tugas-tugas sebelumnya).

Instalasi (pilih sesuai OS, semua gratis):
```bash
# Mac (Homebrew)
brew install gitleaks

# Linux/Windows: download binary dari https://github.com/gitleaks/gitleaks/releases
```

Jalankan dari root repo kalian:
```bash
gitleaks detect --source . --verbose --report-path tugas-14-keamanan-cloud/bukti/gitleaks-report.json
```

- Jika ditemukan kredensial (termasuk yang sengaja dibuat contoh di Tugas 13 `bad_app.py` — itu memang ditaruh di sana **sebagai bahan latihan**, bukan kredensial asli), dokumentasikan temuannya.
- Simpan laporan (`gitleaks-report.json`) di folder `bukti/`.

### Bagian 2 — Praktik GitHub Secrets

1. Buat **GitHub Secret** di repo fork kalian (Settings → Secrets and variables → Actions), misalnya secret bernama `DUMMY_API_KEY` berisi nilai contoh (bukan kredensial asli).
2. Lengkapi `# TODO` di [`../.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) — workflow GitHub Actions sederhana yang **memakai** secret tersebut sebagai environment variable saat berjalan, TANPA pernah menampilkan nilainya di log. **Catatan penting:** GitHub Actions hanya mengenali workflow yang berada di `.github/workflows/` pada **root repositori**, bukan di dalam folder tugas — karena itu file workflow-nya ditaruh di root, cukup dibatasi (`paths:`) agar hanya terpicu saat folder `tugas-14-keamanan-cloud/` berubah.
3. Jalankan workflow (push ke repo, atau trigger manual di tab Actions), tunjukkan di log bahwa secret tidak pernah tercetak dalam bentuk plain text (GitHub otomatis mask nilai secret di log — buktikan ini).
4. Screenshot halaman Settings → Secrets (tanpa membuka nilai secret-nya, cukup nama secretnya) dan log run workflow, simpan di `bukti/`.

### Bagian 3 — Analisis Shared Responsibility Model

Tulis di `README.md`:
1. Dalam kebocoran *access key* di skenario ini, bagian mana yang jadi **tanggung jawab penyedia cloud** dan bagian mana yang jadi **tanggung jawab pengguna** (developer)? Gunakan kerangka *Shared Responsibility Model*.
2. Kaitkan dengan `.gitignore` — jelaskan kenapa file `.env` (berisi config asli, ingat Tugas 13) **tidak boleh** ikut ter-commit, dan bagaimana `.gitignore` mencegah ini (lihat contoh di `.gitignore` folder ini).
3. Jelaskan konsep **least privilege** dalam IAM — kenapa access key sebaiknya dibatasi izinnya (mis. hanya bisa baca, tidak bisa hapus) dibanding memberi akses penuh (admin/root) ke semua service.



## Analisis Keamanan Cloud

### 1. Shared Responsibility Model pada Kasus Kebocoran Access Key

Dalam *Shared Responsibility Model*, keamanan cloud merupakan tanggung jawab bersama antara penyedia layanan cloud dan pengguna layanan. Keduanya memiliki bagian tanggung jawab yang berbeda.

**Tanggung jawab penyedia cloud (Cloud Provider):**
- Menjaga keamanan infrastruktur fisik pusat data, server, jaringan, dan perangkat keras yang digunakan untuk menyediakan layanan cloud.
- Menyediakan mekanisme keamanan untuk mengelola identitas dan akses, seperti IAM, pengaturan permission, serta pengelolaan access key.
- Menyediakan fitur pemantauan aktivitas dan pencatatan log agar aktivitas penggunaan layanan dapat diaudit.
- Menjaga ketersediaan dan keamanan platform cloud sesuai layanan yang disediakan.

**Tanggung jawab pengguna/developer (Cloud Customer):**
- Menjaga kerahasiaan access key, API key, password, dan kredensial lainnya.
- Tidak menyimpan kredensial asli langsung di source code atau mengunggahnya ke repositori publik.
- Mengatur hak akses akun dan access key sesuai kebutuhan aplikasi.
- Menggunakan `.gitignore` agar file konfigurasi rahasia seperti `.env` tidak ikut ter-commit.
- Melakukan pemeriksaan repositori secara berkala, memantau penggunaan kredensial, serta mencabut dan mengganti key apabila terindikasi bocor.

Pada skenario tugas ini, access key ditemukan dalam riwayat commit GitHub. Hal tersebut terutama termasuk tanggung jawab pengguna/developer karena developer mengelola source code dan menentukan informasi apa yang diunggah ke repositori. Penyedia cloud tetap bertanggung jawab menyediakan fitur IAM, pengelolaan kredensial, dan log aktivitas, tetapi tidak dapat sepenuhnya mencegah pengguna membagikan secret secara tidak sengaja melalui repositori publik.

Dengan demikian, keamanan cloud tidak hanya bergantung pada perlindungan infrastruktur penyedia layanan. Kebiasaan developer dalam mengelola kredensial dan konfigurasi juga menjadi bagian penting dari keamanan keseluruhan sistem.

### 2. Fungsi `.gitignore` dalam Melindungi File `.env`

File `.env` biasanya digunakan untuk menyimpan konfigurasi aplikasi, seperti API key, password database, dan alamat koneksi database. Nilai di dalam file tersebut dapat bersifat rahasia sehingga tidak seharusnya dibagikan melalui repositori GitHub, terutama jika repositori dapat diakses oleh publik.

Pada proyek ini, file `.gitignore` sudah memuat aturan berikut:

```gitignore
.env
*.pem
*.key
venv/
__pycache__/
```

Aturan `.env` membuat Git mengabaikan file dengan nama tersebut sehingga file konfigurasi lokal tidak ikut ditambahkan ke commit secara tidak sengaja. Aturan `*.pem` dan `*.key` juga membantu mencegah file yang umumnya berisi sertifikat atau private key ikut terunggah. Sementara itu, `venv/` dan `__pycache__/` mengabaikan direktori lingkungan virtual dan cache Python yang tidak perlu disimpan dalam repositori.

File `.env.example` disediakan sebagai template agar anggota tim mengetahui nama variabel konfigurasi yang dibutuhkan tanpa membagikan nilai rahasia yang sebenarnya. Contohnya:

```env
DUMMY_API_KEY=isi-nilai-asli-di-sini
DATABASE_URL=isi-nilai-asli-di-sini
```

Anggota tim dapat menyalin template tersebut menjadi `.env`, kemudian mengisi nilai konfigurasi lokal masing-masing. File `.env.example` boleh di-commit selama tidak berisi kredensial asli.

Perlu diperhatikan bahwa `.gitignore` tidak otomatis menghapus file yang sudah terlanjur di-commit atau menghilangkan data dari riwayat Git. Jika secret pernah terunggah, langkah penanganannya adalah mencabut atau merotasi secret tersebut terlebih dahulu, kemudian membersihkan riwayat repositori jika diperlukan.

### 3. Konsep Least Privilege dalam IAM

*Least privilege* adalah prinsip pemberian hak akses seminimal mungkin kepada pengguna, aplikasi, atau service account agar hanya dapat melakukan aktivitas yang memang dibutuhkan untuk menjalankan tugasnya.

Sebagai contoh, apabila sebuah aplikasi hanya perlu membaca data dari penyimpanan cloud, access key yang digunakan cukup diberikan izin untuk membaca data. Aplikasi tersebut tidak perlu memperoleh izin untuk menghapus file, mengubah konfigurasi layanan, atau mengelola seluruh resource cloud.

Perbandingannya adalah sebagai berikut:

| Aspek | Akses penuh (Admin/Root) | Least Privilege |
|---|---|---|
| Hak akses | Dapat mengelola banyak layanan dan resource | Hanya izin yang dibutuhkan |
| Risiko jika key bocor | Dampak dapat meluas ke banyak layanan | Dampak lebih terbatas sesuai izin |
| Penggunaan | Tidak cocok untuk kebutuhan aplikasi sehari-hari | Lebih sesuai untuk akses aplikasi |
| Pengelolaan | Lebih sulit membatasi dampak kesalahan | Lebih mudah mengontrol dan mengaudit akses |

Jika access key dengan hak admin bocor, pihak yang tidak berwenang berpotensi mengubah konfigurasi, menghapus data, atau mengakses layanan lain yang berada dalam cakupan izin tersebut. Sebaliknya, apabila key hanya memiliki izin baca pada resource tertentu, kemungkinan tindakan berbahaya dapat dibatasi.

Oleh karena itu, setiap access key sebaiknya dibuat dengan permission sesuai kebutuhan, dipisahkan berdasarkan fungsi aplikasi, dan ditinjau secara berkala. Jika sudah tidak digunakan atau terindikasi bocor, key harus segera dinonaktifkan atau dirotasi.

### 4. Hasil Praktik GitHub Secrets

Pada praktik ini, repository secret dengan nama `DUMMY_API_KEY` telah ditambahkan melalui menu **Settings → Secrets and variables → Actions**. Nilai secret digunakan oleh workflow sebagai environment variable sehingga tidak perlu ditulis langsung di dalam file workflow.

Berdasarkan screenshot pada folder `bukti/`, workflow `demo-secret-usage` berhasil dijalankan. Pada log, nilai environment variable ditampilkan sebagai `***`, sedangkan workflow hanya menampilkan panjang key dan hasil simulasi tanda tangan request. Dengan demikian, screenshot menunjukkan bahwa nilai secret tidak ditampilkan sebagai teks biasa pada log yang diperiksa.

Praktik ini memperlihatkan bahwa GitHub Secrets dapat digunakan untuk memisahkan kredensial dari source code. Namun, masking bukan pengganti pengelolaan secret yang aman. Developer tetap harus menghindari perintah yang sengaja mencetak secret, membatasi akses repository dan workflow, serta tidak memasukkan kredensial asli ke dalam log.

### 5. Kesimpulan

Dari kegiatan audit ini, dapat disimpulkan bahwa kebocoran kredensial tidak selalu disebabkan oleh kelemahan infrastruktur cloud. Kesalahan dalam pengelolaan source code dan konfigurasi oleh developer juga dapat menimbulkan risiko keamanan yang serius.

Pemindaian Gitleaks membantu menemukan secret yang pernah masuk ke riwayat commit, sedangkan `.gitignore` dan GitHub Secrets membantu mencegah kredensial tersimpan secara langsung di repositori. Penerapan prinsip least privilege juga dapat membatasi dampak apabila access key jatuh ke pihak yang tidak berwenang.

Ke depannya, pemeriksaan secret sebaiknya menjadi bagian dari proses pengembangan aplikasi, bukan hanya dilakukan ketika terjadi masalah.

## Struktur Submission

```
tugas-14-keamanan-cloud/
├── README.md                          # Analisis Shared Responsibility Model + Least Privilege
├── JURNAL.md
├── .gitignore                          # Sudah disediakan sebagai contoh
├── .env.example                        # Template config (nilai asli TIDAK PERNAH di-commit)
└── bukti/
    ├── gitleaks-report.json
    └── (screenshot GitHub Secrets settings, log workflow run)

# Catatan: file workflow-nya ada di root repo, BUKAN di folder ini:
# .github/workflows/tugas-14-ci-example.yml   # Lengkapi TODO di sini
```

## Rubrik Penilaian (Tugas 14)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Hasil scan Gitleaks & dokumentasinya | 25% | Laporan lengkap, temuan (jika ada) dijelaskan |
| Implementasi GitHub Secrets & workflow | 30% | Secret dipakai benar, tidak pernah tercetak plain text di log |
| Analisis Shared Responsibility Model | 30% | Pemetaan tanggung jawab spesifik ke skenario kebocoran, bukan definisi umum |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |


## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum Shared Responsibility Model/IAM untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di workflow atau analisis akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menjelaskan mengapa GitHub bisa otomatis mem-mask nilai secret di log Actions (apa mekanismenya, dan apa keterbatasannya — mis. tetap bisa bocor jika secret di-decode/encode ulang dalam log).
