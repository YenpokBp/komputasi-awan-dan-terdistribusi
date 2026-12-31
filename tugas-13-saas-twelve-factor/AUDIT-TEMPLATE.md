# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** yencefran

## Factor I — Codebase

**Temuan:** Pada `bad_app.py`, tidak ditemukan pelanggaran langsung yang menunjukkan bahwa aplikasi menggunakan lebih dari satu codebase. Namun, penerapan prinsip Codebase tetap perlu diperhatikan dalam proses pengembangan. Kode aplikasi sebaiknya disimpan dalam satu repository version control, seperti Git, sehingga setiap perubahan dapat dilacak dan beberapa lingkungan deploy (development, testing, dan production) dapat menggunakan codebase yang sama.

Jika pengembangan dilakukan dengan menyalin file secara manual ke setiap lingkungan, terdapat risiko perbedaan versi kode dan kesulitan melacak perubahan.

**Perbaikan:** 
- Menyimpan source code aplikasi dalam satu repository Git.
- Menggunakan repository yang sama untuk kebutuhan development, testing, dan production.
- Mengelola perbedaan lingkungan melalui konfigurasi, bukan dengan membuat salinan kode aplikasi yang berbeda.
- Mempertahankan `bad_app.py` sebagai bukti kondisi sebelum perbaikan dan menggunakan `fixed_app.py` sebagai versi hasil perbaikan.


## Factor II — Dependencies

**Temuan:** 
Pada `bad_app.py`, terdapat penggunaan library eksternal `requests` melalui perintah `import requests`. Namun, dependency tersebut tidak dideklarasikan pada file dependency di kondisi awal. Akibatnya, aplikasi dapat berjalan di komputer developer yang sudah memiliki package tersebut, tetapi berpotensi gagal ketika dijalankan di komputer atau server lain yang belum memasangnya.

Kondisi ini membuat kebutuhan aplikasi tidak terdokumentasi secara eksplisit dan dapat menyebabkan perbedaan lingkungan saat proses deployment.


**Perbaikan:** 
Mendeklarasikan dependency aplikasi di `app/requirements.txt` dan mengunci versinya agar instalasi dapat dilakukan secara konsisten. Dependency yang digunakan adalah:

```text
requests==2.34.2
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
urllib3==2.8.0
```

Dengan deklarasi tersebut, dependency dapat dipasang menggunakan perintah:

```bash
pip install -r app/requirements.txt
```

Selain itu, penggunaan virtual environment disarankan agar dependency aplikasi terisolasi dari package Python milik sistem atau proyek lain.

## Factor III — Config

**Temuan 1:** 
Terdapat konfigurasi sensitif yang ditulis langsung di dalam source code, yaitu:

- `DATABASE_URL`: berisi alamat database, username, dan password.
- `PAYMENT_API_KEY`: berisi API key untuk mengakses layanan payment gateway.
- URL endpoint payment gateway ditulis langsung pada fungsi `kirim_notifikasi_pembayaran()`.

Cara ini berisiko karena informasi sensitif dapat ikut tersimpan dalam repository dan sulit dibedakan antara konfigurasi development dan production.
**Perbaikan 1:** 
Memindahkan konfigurasi tersebut ke environment variable. Pada `fixed_app.py`, konfigurasi dibaca menggunakan `os.environ` melalui fungsi `muat_config()`. Aplikasi juga memeriksa apakah variabel wajib sudah tersedia sebelum melanjutkan proses.

Contoh konfigurasi dapat dilihat pada `.env.example`:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/orders
PAYMENT_API_KEY=isi_dengan_api_key_payment_gateway
PAYMENT_NOTIFY_URL=https://api.paymentgateway.example.com/v1/notify
LOG_PATH=logs/app.log
```

Nilai pada file contoh tersebut harus disesuaikan dengan lingkungan masing-masing. Kredensial asli tidak boleh dimasukkan ke repository. Pada implementasi `fixed_app.py`, endpoint notifikasi juga diambil dari `PAYMENT_NOTIFY_URL`, bukan ditulis langsung di dalam fungsi.

**Temuan 2:** 
Pada `bad_app.py`, lokasi penyimpanan log ditentukan menggunakan path absolut:

```python
LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"
```

Path tersebut bergantung pada struktur direktori dan sistem operasi komputer developer. Ketika aplikasi dipindahkan ke server atau komputer lain, lokasi tersebut kemungkinan tidak tersedia sehingga proses pencatatan log dapat gagal.
**Perbaikan 2:** 
Menghilangkan ketergantungan terhadap path file lokal dengan mengarahkan log ke `stdout` menggunakan modul `logging`:

```python
logging.basicConfig(
    stream=sys.stdout,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
```

Dengan pendekatan ini, log dapat ditangani oleh lingkungan runtime atau platform deployment tanpa aplikasi harus menentukan lokasi file log secara spesifik. Nilai `LOG_PATH` masih dicantumkan sebagai contoh konfigurasi, tetapi tidak digunakan oleh `fixed_app.py`.

## Ringkasan Perubahan di `fixed_app.py`

Perubahan yang dilakukan dari `bad_app.py` ke `fixed_app.py` adalah:

1. **Konfigurasi dipindahkan ke environment variable.** `DATABASE_URL`, `PAYMENT_API_KEY`, dan `PAYMENT_NOTIFY_URL` tidak lagi ditulis langsung di source code.
2. **Validasi konfigurasi ditambahkan.** Fungsi `muat_config()` memeriksa variabel wajib dan menghentikan aplikasi jika ada konfigurasi yang belum diisi.
3. **Dependency dideklarasikan secara eksplisit.** Library `requests` beserta dependency terkait dicantumkan dengan versi terkunci di `requirements.txt`.
4. **Path log lokal dihilangkan.** Pencatatan log menggunakan `logging` yang diarahkan ke `stdout`.
5. **Informasi sensitif tidak ditampilkan.** URL database tidak dicetak ke terminal karena dapat mengandung username dan password.
6. **Request eksternal diberi timeout.** Pemanggilan payment gateway menggunakan `timeout=10` agar aplikasi tidak menunggu tanpa batas ketika layanan eksternal tidak merespons.

Secara keseluruhan, perbaikan membuat konfigurasi lebih mudah disesuaikan antarlingkungan, dependency lebih jelas, dan aplikasi tidak lagi bergantung pada path lokal milik developer.