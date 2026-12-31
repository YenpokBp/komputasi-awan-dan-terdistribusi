# Jurnal Proses — Tugas 15

## Pemilihan konsep integrasi

- **Konsep dari Tugas 1–7 yang diintegrasikan:** Message Queue / Message-Oriented Middleware dari Tugas 4.
- **Alasan pemilihan:** Konsep message queue cocok untuk sistem Smart City karena beberapa sensor dapat mengirim data tanpa harus menunggu processor atau storage siap. RabbitMQ digunakan sebagai perantara agar publisher dan consumer tidak bergantung secara langsung satu sama lain. Ketika processor berhenti, pesan tetap dapat menunggu di antrean untuk diproses kemudian.
- **Penerapan dalam proyek:** Sensor udara, lampu, dan parkir mengirim data JSON ke queue `sensor_data`. Processor mengambil pesan dari queue dan menyimpannya ke bucket `smart-city-data` pada MinIO.

## Kendala end-to-end

- **Kendala yang diperhatikan:** Integrasi RabbitMQ dan MinIO membutuhkan urutan proses yang tepat. Pesan tidak boleh dihapus dari antrean sebelum object berhasil disimpan ke storage.
- **Penanganan:** Publisher menggunakan publisher confirmation dan pesan persistent. Pada sisi consumer digunakan manual acknowledgment. `basic_ack()` dipanggil setelah `put_object()` berhasil, sedangkan ketika penyimpanan gagal pesan dikembalikan ke antrean menggunakan `basic_nack(..., requeue=True)`.
- **Hasil:** Berdasarkan bukti terminal dan dashboard MinIO, data dari ketiga sensor berhasil dikirim dan tersimpan sebagai object JSON pada bucket `smart-city-data`.

## Skenario gangguan (consumer mati lalu nyala lagi)

- **Langkah pengujian:** Program processor dihentikan sementara publisher tetap berjalan. Setelah pesan terkumpul di RabbitMQ, publisher dihentikan dan processor dijalankan kembali.
- **Hasil pengamatan:**
  - Jumlah object di MinIO ketika processor mati: **81 object**.
  - Jumlah pesan yang menunggu pada antrean RabbitMQ: **69 pesan**.
  - Jumlah object setelah processor aktif kembali dan antrean diproses: **150 object**.
- **Analisis:** Hasil akhir sesuai dengan perhitungan 81 + 69 = 150. Antrean yang sebelumnya berisi 69 pesan menjadi kosong setelah processor berjalan kembali. Hal ini menunjukkan bahwa pesan yang tertunda berhasil diproses dan disimpan ke MinIO. Pengujian ini menjadi bukti bahwa message queue membantu memisahkan proses pengiriman dan penyimpanan data.

## Refleksi Akhir Semester

- **Bagian tersulit sepanjang semester:** Menurut kelompok kami, bagian tersulit adalah menghubungkan konsep yang dipelajari secara terpisah menjadi sebuah sistem yang benar-benar berjalan. Setiap komponen memiliki cara kerja dan kemungkinan gangguan masing-masing. Pada proyek akhir, kami perlu memastikan sensor dapat mengirim data, broker dapat menampung pesan, dan processor dapat menyimpan data dengan mekanisme acknowledgment yang sesuai.
- **Bagaimana 15 tugas saling terhubung (dari sudut pandang kelompok kami):** Tugas-tugas selama semester memberikan pemahaman secara bertahap. Materi pemrograman dan komunikasi menjadi dasar untuk membangun komponen aplikasi. Materi sistem terdistribusi memperkenalkan komunikasi antarkomponen, message queue, koordinasi, dan konsistensi. Materi komputasi awan memperkenalkan pengelolaan infrastruktur, deployment, storage, serta keamanan. Pada Tugas 15, pemahaman tersebut diterapkan bersama dalam prototipe Smart City yang mengirim data sensor melalui RabbitMQ dan menyimpannya di MinIO.
- **Pelajaran yang diperoleh:** Sistem yang baik tidak hanya dinilai dari keberhasilan ketika semua layanan berjalan normal, tetapi juga dari perilakunya ketika salah satu komponen mengalami gangguan. Antrean pesan, persistent message, dan acknowledgment membantu sistem tetap dapat memproses data setelah processor aktif kembali.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 31/12/2026 | ChatGPT | Bagaimana cara menghubungkan beberapa sensor dengan message queue dan object storage untuk studi kasus Smart City? | AI menyarankan alur sensor sebagai publisher, RabbitMQ sebagai broker, processor sebagai consumer, dan MinIO sebagai object storage. | Menggunakan ide tersebut untuk menjelaskan arsitektur berdasarkan file program dan konfigurasi Docker Compose yang tersedia. |
| 31/12/2026 | ChatGPT | Mengapa sensor sebaiknya tidak langsung menyimpan data ke MinIO? | AI menjelaskan asynchronous decoupling, yaitu publisher dan consumer dapat bekerja secara terpisah sehingga pesan dapat menunggu ketika consumer tidak aktif. | Mengaitkan penjelasan tersebut dengan implementasi RabbitMQ dan hasil pengujian ketika processor dihentikan. |
| 31/12/2026 | ChatGPT | Apa fungsi durable queue, persistent message, publisher confirmation, dan manual acknowledgment pada RabbitMQ? | AI menjelaskan peran masing-masing konfigurasi dalam membantu menjaga pesan dan mengatur kapan pesan dianggap selesai diproses. | Memeriksa pemanggilan fungsi pada `sensor_publisher.py` dan `consumer_to_storage.py`, lalu menuliskan fungsi yang sesuai dengan implementasinya. |
| 31/12/2026 | ChatGPT | Bagaimana menjelaskan hasil pengujian ketika processor mati, tetapi sensor tetap mengirim data? | AI menyarankan membandingkan jumlah object sebelum gangguan, jumlah pesan yang menunggu, dan jumlah object setelah processor aktif kembali. | Menggunakan angka dari screenshot, yaitu 81 object, 69 pesan, dan 150 object, kemudian memeriksa kesesuaiannya melalui perhitungan 81 + 69 = 150. |
| 31/12/2026 | ChatGPT | Apa saja batasan yang perlu ditulis pada laporan prototipe Smart City lokal? | AI menyarankan mencatat keterbatasan seperti penggunaan satu broker, kredensial lokal, belum adanya dashboard analitik, dan belum adanya mekanisme monitoring produksi. | Memilih batasan yang benar-benar sesuai dengan konfigurasi Docker Compose dan kode program, kemudian menuliskannya sebagai peluang pengembangan. |
| 31/12/2026 | ChatGPT | Bagaimana menyusun refleksi akhir semester yang menghubungkan materi sistem terdistribusi dan komputasi awan? | AI menyarankan refleksi yang menghubungkan materi komunikasi antarkomponen, message queue, koordinasi, deployment, storage, dan keamanan. | Menyusun ulang ide tersebut dengan mengaitkannya pada alur proyek akhir dan pengalaman integrasi komponen. |
