"""
Tugas 13 - Versi perbaikan dari bad_app.py (Twelve-Factor App).

Semua konfigurasi dibaca dari environment variable (Factor III).
Dependency tercantum dengan versi terkunci di requirements.txt (Factor II).
Log ditulis ke stdout, sehingga tidak bergantung pada path file lokal.
"""

import logging
import os
import sys

import requests

WAJIB = ("DATABASE_URL", "PAYMENT_API_KEY", "PAYMENT_NOTIFY_URL")

logging.basicConfig(
    stream=sys.stdout,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("foodgo")


def muat_config():
    """Baca konfigurasi dari environment; berhenti jika ada yang belum diisi."""
    kurang = [nama for nama in WAJIB if not os.environ.get(nama)]
    if kurang:
        sys.exit(f"Environment variable belum diisi: {', '.join(kurang)}")
    return {nama: os.environ[nama] for nama in WAJIB}


def kirim_notifikasi_pembayaran(config, user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal (contoh, tidak dipanggil di main)."""
    response = requests.post(
        config["PAYMENT_NOTIFY_URL"],
        headers={"Authorization": f"Bearer {config['PAYMENT_API_KEY']}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


if __name__ == "__main__":
    muat_config()
    # URL database tidak dicetak karena memuat password.
    logger.info("Konfigurasi database dimuat")
    logger.info("Aplikasi dimulai")