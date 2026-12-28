"""
Tugas 15 - Processor: konsumsi data sensor dari RabbitMQ, simpan ke MinIO
sebagai object JSON (simulasi menyimpan data ke "cloud storage").
"""

import io
import json
from datetime import datetime
import pika
from minio import Minio

# Pengaturan RabbitMQ
RABBITMQ_HOST = "localhost"
QUEUE_NAME = "sensor_data"

# Pengaturan MinIO (sesuai default docker-compose)
MINIO_ENDPOINT = "localhost:9000"
MINIO_ACCESS_KEY = "minioadmin"
MINIO_SECRET_KEY = "minioadmin"
BUCKET_NAME = "smart-city-data"

def hubungkan_minio():
    """Membuka koneksi ke MinIO dan membuat bucket jika belum ada."""
    client = Minio(
        MINIO_ENDPOINT,
        access_key=MINIO_ACCESS_KEY,
        secret_key=MINIO_SECRET_KEY,
        secure=False,
    )

    if not client.bucket_exists(BUCKET_NAME):
        client.make_bucket(BUCKET_NAME)
        print(f"[MINIO] Bucket '{BUCKET_NAME}' berhasil dibuat.")

    return client

def simpan_ke_minio(minio_client, data_dict):
    """Menyimpan satu dictionary Python sebagai file JSON di MinIO."""
    id_sensor = data_dict.get("sensor_id", "unknown")
    waktu_file = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    nama_file = f"{id_sensor}/{waktu_file}.json"

    # Ubah dictionary ke bytes JSON agar bisa di-upload ke MinIO
    isi_bytes = json.dumps(data_dict, indent=2).encode("utf-8")

    minio_client.put_object(
        BUCKET_NAME,
        nama_file,
        io.BytesIO(isi_bytes),
        length=len(isi_bytes),
        content_type="application/json",
    )
    return nama_file

def main():
    # 1. Siapkan MinIO
    minio_client = hubungkan_minio()

    # 2. Siapkan koneksi ke RabbitMQ
    koneksi = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = koneksi.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    # 3. Fungsi yang otomatis jalan setiap ada 1 pesan masuk
    def saat_pesan_masuk(ch, method, properties, body):
        data = json.loads(body.decode("utf-8"))
        nama_file = simpan_ke_minio(minio_client, data)
        print(f"[SIMPAN] {BUCKET_NAME}/{nama_file}")

        # Beri tanda ke RabbitMQ bahwa pesan sudah aman tersimpan
        ch.basic_ack(delivery_tag=method.delivery_tag)

    # 4. Mulai mendengarkan antrean
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=saat_pesan_masuk)
    print("Menunggu data dari RabbitMQ... Tekan Ctrl+C untuk berhenti.")

    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print("\nProgram consumer selesai.")
    finally:
        koneksi.close()

if __name__ == "__main__":
    main()
