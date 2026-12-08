"""
Tugas 13 - Contoh Aplikasi "Sesudah" Audit Twelve-Factor App (Factor III: Config)
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_required_env(key: str) -> str:
    """Mengambil environment variable wajib; hentikan aplikasi jika belum diatur."""
    value = os.getenv(key)
    if not value:
        raise RuntimeError(
            f"Konfigurasi wajib '{key}' tidak ditemukan di environment variable."
        )
    return value

DATABASE_URL = get_required_env("DATABASE_URL")
PAYMENT_API_KEY = get_required_env("PAYMENT_API_KEY")
PAYMENT_NOTIFY_URL = os.getenv(
    "PAYMENT_NOTIFY_URL", "https://api.paymentgateway.example.com/v1/notify"
)
LOG_PATH = os.getenv("LOG_PATH", "logs/app.log")

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal menggunakan konfigurasi env."""
    response = requests.post(
        PAYMENT_NOTIFY_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code

def catat_log(pesan):
    """Mencatat log ke path portabel (membuat folder otomatis jika belum ada)."""
    log_dir = os.path.dirname(LOG_PATH)
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(pesan + "\n")


if __name__ == "__main__":
    print("Menghubungkan ke database... (konfigurasi berhasil dimuat dari environment)")
    catat_log("Aplikasi dimulai")