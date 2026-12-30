"""
Tugas 15 - Processor: konsumsi data sensor dari RabbitMQ, simpan ke MinIO
sebagai object JSON (simulasi menyimpan data ke "cloud storage").
"""

import io
import json
import time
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
    nama_file = f"{id_sensor}/{data_dict['id_pesan']}.json"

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
    minio_client = None

    def saat_pesan_masuk(ch, method, properties, body):
        try:
            data = json.loads(body.decode("utf-8"))
            nama_file = simpan_ke_minio(minio_client, data)
        except (ValueError, KeyError) as e:
            print(f"[BUANG] Pesan rusak: {e!r}")
            ch.basic_reject(delivery_tag=method.delivery_tag, requeue=False)
            return
        except Exception as e:
            print(f"[TUNDA] Gagal menyimpan ({e!r}), pesan dikembalikan ke antrean")
            ch.connection.sleep(3)
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)
            return

        print(f"[SIMPAN] {BUCKET_NAME}/{nama_file}")
        ch.basic_ack(delivery_tag=method.delivery_tag)  # hanya setelah tersimpan

    while True:
        try:
            minio_client = hubungkan_minio()
            koneksi = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            channel = koneksi.channel()
            channel.queue_declare(queue=QUEUE_NAME, durable=True)
            channel.basic_qos(prefetch_count=1)
            channel.basic_consume(queue=QUEUE_NAME, on_message_callback=saat_pesan_masuk)
            print("Menunggu data dari RabbitMQ... Tekan Ctrl+C untuk berhenti.")
            channel.start_consuming()
        except KeyboardInterrupt:
            print("\nProgram consumer selesai.")
            break
        except Exception as e:
            print(f"[ULANG] Layanan belum siap ({e!r}), coba lagi 3 detik")
            time.sleep(3)


if __name__ == "__main__":
    main()