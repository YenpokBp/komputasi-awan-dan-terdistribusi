# Tugas 15 (Pekan 15) — Studi Kasus Akhir: Prototipe Smart City

**Materi terkait:** Integrasi Sistem Terdistribusi dan Komputasi Awan.

## 1. Gambaran Studi Kasus

Proyek ini membangun prototipe sederhana sistem **Smart City** yang menerima data dari beberapa sensor, kemudian menyimpan data tersebut ke penyimpanan berbasis object storage. Sensor yang disimulasikan terdiri dari sensor kualitas udara, sensor lampu jalan, dan sensor parkir.

Sistem dirancang agar sensor tidak perlu berkomunikasi langsung dengan media penyimpanan. Data dikirim terlebih dahulu ke message broker, sehingga proses pengiriman dan penyimpanan dapat berjalan secara terpisah.

## 2. Arsitektur Sistem

Komponen yang digunakan:

- **Sensor Publisher (Python):** menjalankan tiga sensor simulasi menggunakan thread terpisah. Setiap sensor menghasilkan data secara berkala.
- **RabbitMQ:** berfungsi sebagai message broker dengan antrean `sensor_data`. Komponen ini menampung pesan sebelum diproses.
- **Processor/Consumer (Python):** mengambil pesan dari RabbitMQ, mengubah JSON menjadi object, lalu menyimpannya ke MinIO.
- **MinIO:** object storage yang kompatibel dengan API S3 dan digunakan sebagai simulasi cloud storage lokal. Data disimpan pada bucket `smart-city-data`.

### Diagram arsitektur

```mermaid
flowchart LR
    A[Sensor Udara] --> Q[(RabbitMQ<br/>Queue: sensor_data)]
    B[Sensor Lampu] --> Q
    C[Sensor Parkir] --> Q
    Q --> P[Processor / Consumer]
    P -->|Simpan object JSON| M[(MinIO<br/>Bucket: smart-city-data)]
    P -.->|ACK setelah penyimpanan berhasil| Q
```

Alur kerja dimulai ketika setiap sensor membuat data yang berisi ID pesan, ID sensor, jenis sensor, waktu, dan nilai pengukuran. Data tersebut dikirim dalam format JSON ke antrean RabbitMQ. Processor mengambil pesan dari antrean dan menyimpannya sebagai object JSON di MinIO. Pesan baru di-acknowledge setelah proses penyimpanan berhasil.

## 3. Konsep Sistem Terdistribusi yang Diintegrasikan

Konsep dari Tugas 1–7 yang dipilih adalah **Message Queue / Message-Oriented Middleware (Tugas 4)**.

Konsep ini dipilih karena sesuai dengan kebutuhan sistem yang memiliki beberapa sumber data dan satu komponen pemroses. Sensor dan processor tidak harus aktif pada waktu yang sama. Ketika processor berhenti sementara, sensor masih dapat mengirimkan pesan ke RabbitMQ. Pesan tersebut akan menunggu sampai processor aktif kembali.

Beberapa keputusan implementasi yang mendukung mekanisme tersebut:

| Implementasi | Fungsi |
|---|---|
| `queue_declare(..., durable=True)` | Membuat antrean yang dikonfigurasi agar tetap tersedia ketika RabbitMQ melakukan restart. |
| `delivery_mode=2` | Mengirim pesan sebagai persistent message agar broker dapat mempertahankannya. |
| `confirm_delivery()` | Meminta konfirmasi broker atas penerimaan pesan oleh publisher. |
| `basic_ack()` setelah `put_object()` | Menghapus pesan dari antrean setelah penyimpanan ke MinIO berhasil. |
| `basic_nack(..., requeue=True)` | Mengembalikan pesan ke antrean jika terjadi kegagalan penyimpanan. |
| `prefetch_count=1` | Membatasi jumlah pesan yang dikirim ke consumer dan belum di-acknowledge. |
| `id_pesan` sebagai nama object | Membuat nama object unik sehingga pengiriman ulang pesan yang sama menargetkan object yang sama. |

Dengan pemisahan ini, sensor tidak perlu mengetahui kondisi MinIO. Sensor cukup mengirim pesan ke broker, sedangkan processor bertanggung jawab mengambil dan menyimpan data.

## 4. Implementasi dan Cara Menjalankan

### Persiapan

Pastikan Docker dan Python sudah terpasang. Jalankan perintah berikut dari direktori proyek:

```bash
docker compose up -d
python -m venv venv
```

Aktifkan virtual environment sesuai sistem operasi.

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

Instal dependency:

```bash
pip install -r requirements.txt
```

### Menjalankan aplikasi

Buka dua terminal dengan virtual environment yang aktif.

Terminal pertama:

```bash
python processor/consumer_to_storage.py
```

Terminal kedua:

```bash
python sensors/sensor_publisher.py
```

Publisher menjalankan tiga sensor simulasi:
- `sensor-udara-01`, mengirim nilai PM2.5.
- `sensor-lampu-01`, mengirim status ON atau OFF.
- `sensor-parkir-01`, mengirim jumlah tempat parkir terisi.

### Memeriksa hasil

- RabbitMQ Management: `http://localhost:15672` (akun default pada konfigurasi: `guest`).
- MinIO Console: `http://localhost:9001` (akun default pada konfigurasi: `minioadmin`).
- Bucket penyimpanan: `smart-city-data`.

Object disimpan berdasarkan folder ID sensor, dengan nama file berupa ID pesan, misalnya `sensor-udara-01/<id_pesan>.json`.

## 5. Pengujian End-to-End

Pengujian dilakukan dengan menjalankan publisher dan processor secara bersamaan. Berdasarkan screenshot, processor berhasil menerima pesan dari RabbitMQ dan menyimpan data JSON ke MinIO. Bucket `smart-city-data` menampilkan object yang dikelompokkan berdasarkan jenis sensor.

Bukti yang disertakan:
- `bukti/01-sistem-end-to-end.png`: terminal publisher dan processor yang memperlihatkan proses pengiriman serta penyimpanan data.
- `bukti/02-isi-bucket-minio.png`: tampilan bucket MinIO dan folder object dari ketiga sensor.

## 6. Skenario Gangguan: Processor Dimatikan

Pengujian gangguan dilakukan dengan menghentikan program processor sementara publisher tetap berjalan. Dalam kondisi ini, pesan dari sensor tetap masuk ke antrean RabbitMQ, tetapi belum dipindahkan ke MinIO. Setelah pengiriman sensor dihentikan, processor dijalankan kembali untuk memproses pesan yang tertunda.

Hasil pengamatan berdasarkan bukti pengujian:

| Pengukuran | Jumlah |
|---|---:|
| Object di MinIO saat processor mati (A) | 81 |
| Pesan menunggu di antrean RabbitMQ (B) | 69 |
| Object di MinIO setelah processor aktif kembali (C) | 150 |

Perhitungannya:

**C = A + B = 81 + 69 = 150 object.**

Ketika processor mati, RabbitMQ menampilkan 69 pesan berstatus `Ready`, sedangkan jumlah object di MinIO tercatat 81. Setelah processor dinyalakan kembali, antrean menjadi kosong dan jumlah object di MinIO menjadi 150. Hasil ini menunjukkan bahwa pesan yang tertampung di antrean berhasil diproses dan disimpan setelah consumer aktif kembali.

Bukti skenario gangguan:
- `bukti/02c-jumlah-object-saat-processor-mati.png`: jumlah object MinIO saat processor berhenti.
- `bukti/03-antrean-saat-processor-mati.png`: RabbitMQ menunjukkan 69 pesan menunggu.
- `bukti/04-antrean-setelah-processor-nyala.png`: antrean kembali kosong setelah diproses.
- `bukti/05-jumlah-object-akhir.png`: jumlah object akhir sebanyak 150.

Pengujian tersebut memperlihatkan manfaat **asynchronous decoupling**: proses pengiriman data dari sensor tidak harus berhenti hanya karena processor sedang tidak berjalan.

## 7. Batasan dan Catatan Pengembangan

Prototipe ini masih berjalan secara lokal dan menggunakan satu instance RabbitMQ serta satu instance MinIO. Kredensial MinIO dan alamat layanan masih ditulis langsung pada kode processor, sehingga untuk penggunaan nyata sebaiknya dipindahkan ke environment variable atau secret manager.

Selain itu, ketika RabbitMQ tidak dapat dihubungi, publisher mencoba menyambung ulang dan mempertahankan pesan yang sedang dikirim. Namun, implementasi ini belum menyediakan penyimpanan lokal untuk menampung seluruh data sensor selama broker benar-benar tidak tersedia. Sistem juga belum memiliki dashboard analitik, autentikasi sensor, enkripsi komunikasi, maupun mekanisme monitoring produksi.

Penggunaan ID pesan sebagai nama object membantu mencegah object duplikat ketika pesan yang sama diproses ulang, karena object dengan nama yang sama akan ditulis pada key yang sama. Walaupun demikian, sistem produksi tetap memerlukan kebijakan validasi, retensi, dan pemantauan kegagalan yang lebih lengkap.

## 8. Refleksi Akhir Semester

Bagian yang paling menantang dalam proyek ini adalah mengintegrasikan beberapa komponen yang memiliki tugas berbeda agar dapat bekerja sebagai satu alur. Sensor bertugas menghasilkan dan mengirim data, RabbitMQ menjadi perantara, sedangkan processor bertugas mengambil pesan dan menyimpannya ke MinIO. Tantangan lainnya adalah memastikan pesan tidak langsung hilang ketika processor berhenti. Hal tersebut perlu diperhatikan melalui konfigurasi antrean durable, persistent message, publisher confirmation, dan manual acknowledgment.

Menurut kelompok kami, rangkaian 15 tugas selama semester saling berhubungan dalam membangun pemahaman sistem komputasi yang lebih utuh. Materi awal mengenai pemrograman dan komunikasi antarkomponen menjadi dasar untuk memahami bagaimana proses dapat berjalan secara terpisah. Materi sistem terdistribusi seperti RPC, message queue, algoritma terdistribusi, dan konsistensi membantu memahami komunikasi serta koordinasi antarnode. Materi komputasi awan kemudian memperluas pemahaman tentang deployment, infrastruktur, penyimpanan, konfigurasi, dan keamanan layanan.

Pada proyek akhir ini, konsep-konsep tersebut digabungkan menjadi sebuah prototipe yang memiliki sumber data, perantara komunikasi, pemroses, dan penyimpanan. Kami memahami bahwa membangun aplikasi terdistribusi bukan hanya membuat setiap komponen berjalan, tetapi juga memikirkan apa yang terjadi ketika salah satu komponen mengalami gangguan.

## 9. Kesimpulan

Prototipe Smart City berhasil memperlihatkan alur pengiriman data sensor melalui RabbitMQ hingga tersimpan sebagai object JSON di MinIO. Pengujian ketika processor dihentikan menunjukkan bahwa pesan dapat menunggu di antrean dan diproses kembali setelah processor aktif. Dengan demikian, proyek ini mendemonstrasikan penerapan Message Queue dan asynchronous decoupling dalam sistem terdistribusi sederhana.

## 10. Struktur Submission

```text
tugas-15-studi-kasus-akhir/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── requirements.txt
├── sensors/
│   └── sensor_publisher.py
├── processor/
│   └── consumer_to_storage.py
└── bukti/
    ├── 01-sistem-end-to-end.png
    ├── 02-isi-bucket-minio.png
    ├── 02c-jumlah-object-saat-processor-mati.png
    ├── 03-antrean-saat-processor-mati.png
    ├── 04-antrean-setelah-processor-nyala.png
    └── 05-jumlah-object-akhir.png
```

## 11. Rubrik Penilaian

| Komponen | Bobot | Kriteria |
|---|---:|---|
| Sistem end-to-end berjalan | 30% | Data sensor benar-benar sampai dan tersimpan di storage. |
| Integrasi konsep sistem terdistribusi (Tugas 1–7) | 25% | Konsep terlihat bekerja dan dibuktikan melalui skenario gangguan. |
| Kualitas arsitektur dan laporan akhir | 25% | Diagram jelas dan keputusan desain dijelaskan. |
| Refleksi dan proses sepanjang semester | 10% | Menunjukkan pemahaman kumulatif. |
| Proses dan kontribusi kelompok | 10% | Jurnal dan commit history konsisten sepanjang pengerjaan. |


## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI opsi konsep sistem terdistribusi mana yang cocok diintegrasikan untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di `sensor_publisher.py`/`consumer_to_storage.py` atau laporan akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena ini proyek akhir, video demo di `bukti/` wajib lebih lengkap dari tugas lain: tunjukkan sistem berjalan end-to-end, lalu jalankan skenario gangguan (mis. matikan salah satu komponen) secara langsung dalam rekaman yang sama — bukan potongan klip terpisah yang bisa disunting untuk menyembunyikan kegagalan.
