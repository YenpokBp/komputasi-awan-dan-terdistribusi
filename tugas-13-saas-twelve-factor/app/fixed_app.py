
"""
Tugas 13 - Aplikasi Sesudah Audit Twelve-Factor App
Factor I, II, dan III
"""

import os
import logging
import requests
from dotenv import load_dotenv

# Membaca konfigurasi dari file .env jika tersedia
load_dotenv()

# Konfigurasi logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def get_required_env(key: str) -> str:
    """Mengambil environment variable wajib."""
    value = os.getenv(key)
    if not value:
        raise RuntimeError(
            f"Environment variable {key} belum diatur."
        )
    return value


# Konfigurasi aplikasi dari environment variable
DATABASE_URL = get_required_env("DATABASE_URL")
PAYMENT_API_KEY = get_required_env("PAYMENT_API_KEY")

PAYMENT_NOTIFY_URL = os.getenv(
    "PAYMENT_NOTIFY_URL",
    "https://api.paymentgateway.example.com/v1/notify"
)

LOG_PATH = os.getenv("LOG_PATH", "logs/app.log")


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Mengirim notifikasi pembayaran ke payment gateway."""
    response = requests.post(
        PAYMENT_NOTIFY_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


def catat_log(pesan):
    """Mencatat log menggunakan logging."""
    logger.info(pesan)


if __name__ == "__main__":
    logger.info("Konfigurasi database berhasil dimuat.")
    catat_log("Aplikasi dimulai")
