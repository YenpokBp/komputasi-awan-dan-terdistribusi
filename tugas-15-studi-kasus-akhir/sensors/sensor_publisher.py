"""
Tugas 15 - Simulasi Sensor Smart City

Beberapa "sensor" (thread berbeda) mengirim data periodik ke RabbitMQ.
Lengkapi TODO. Pastikan `docker compose up -d` sudah jalan.
"""

import json
import random
import threading
import time
import uuid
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
        "id_pesan": uuid.uuid4().hex,
        "sensor_id": id_sensor,
        "jenis": jenis_sensor,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nilai": nilai,
    }
    return data


def jalankan_sensor(id_sensor, jenis_sensor, jeda_detik):
    """Mengirim data terus-menerus, menyambung ulang jika RabbitMQ terputus."""
    pesan_json = None  # disimpan sampai broker mengonfirmasi sudah menerima

    while True:
        try:
            koneksi = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            channel = koneksi.channel()
            channel.queue_declare(queue=QUEUE_NAME, durable=True)
            channel.confirm_delivery()  # broker wajib mengonfirmasi tiap pesan

            while True:
                if pesan_json is None:
                    pesan_json = json.dumps(buat_data_sensor(id_sensor, jenis_sensor))

                channel.basic_publish(
                    exchange="",
                    routing_key=QUEUE_NAME,
                    body=pesan_json,
                    properties=pika.BasicProperties(delivery_mode=2),
                    mandatory=True,
                )
                print(f"[KIRIM] {id_sensor} -> {pesan_json}")
                pesan_json = None
                koneksi.sleep(jeda_detik)

        except pika.exceptions.AMQPError as e:
            print(f"[ULANG] {id_sensor}: RabbitMQ bermasalah ({e!r}), coba lagi 3 detik")
            time.sleep(3)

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