"""
Tugas 15 - Simulasi Sensor Smart City

Beberapa "sensor" (thread berbeda) mengirim data periodik ke RabbitMQ.
Lengkapi TODO. Pastikan `docker compose up -d` sudah jalan.
"""

import json
import random
import threading
import time
from datetime import datetime
import pika

# Alamat RabbitMQ dan nama antrean (queue)
RABBITMQ_HOST = "localhost"
QUEUE_NAME = "sensor_data"

def buat_data_sensor(id_sensor, jenis_sensor):
    """Membuat data sensor berbentuk dictionary (nanti diubah ke JSON)."""
    if jenis_sensor == "udara":
        nilai = {"pm25": round(random.uniform(10, 100), 1)}
    elif jenis_sensor == "lampu":
        nilai = {"status": random.choice(["ON", "OFF"])}
    else:
        nilai = {"terisi": random.randint(0, 50)}

    data = {
        "sensor_id": id_sensor,
        "jenis": jenis_sensor,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nilai": nilai,
    }
    return data

def jalankan_sensor(id_sensor, jenis_sensor, jeda_detik):
    """Menjalankan satu sensor untuk terus mengirim data ke RabbitMQ."""
    # 1. Buka koneksi ke RabbitMQ
    koneksi = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = koneksi.channel()
    # 2. Pastikan antrean sudah ada (durable=True agar antrean tidak hilang saat restart)
    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    try:
        while True:
            # 3. Buat data sensor lalu ubah menjadi teks JSON
            data = buat_data_sensor(id_sensor, jenis_sensor)
            pesan_json = json.dumps(data)

            # 4. Kirim pesan ke antrean RabbitMQ
            channel.basic_publish(
                exchange="",
                routing_key=QUEUE_NAME,
                body=pesan_json,
                properties=pika.BasicProperties(delivery_mode=2),  #pesan disimpan ke disk
            )
            print(f"[KIRIM] {id_sensor} -> {pesan_json}")
            time.sleep(jeda_detik)  #jeda sebelum kirim lagi

    except KeyboardInterrupt:
        print(f"[STOP] {id_sensor} dihentikan.")
    finally:
        koneksi.close()

if __name__ == "__main__":
    #Daftar sensor: (id_sensor, jenis_sensor, jeda_detik)
    daftar_sensor = [
        ("sensor-udara-01", "udara", 3),
        ("sensor-lampu-01", "lampu", 4),
        ("sensor-parkir-01", "parkir", 5),
    ]
    for id_sensor, jenis, jeda in daftar_sensor:
        thread = threading.Thread(
            target=jalankan_sensor,
            args=(id_sensor, jenis, jeda),
            daemon=True,
        )
        thread.start()

    print("Semua sensor aktif. Tekan Ctrl+C untuk berhenti.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nProgram publisher selesai.")
