
import os
import logging
import requests


# Konfigurasi logging diarahkan ke stdout (terminal)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def get_required_env(name):
    """Mengambil environment variable dan memastikan nilainya tersedia."""
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"Environment variable {name} belum diatur."
        )

    return value


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Mengirim notifikasi pembayaran menggunakan konfigurasi environment."""
    payment_api_key = get_required_env("PAYMENT_API_KEY")
    payment_api_url = get_required_env("PAYMENT_API_URL")

    response = requests.post(
        payment_api_url,
        headers={
            "Authorization": f"Bearer {payment_api_key}"
        },
        json={
            "user_id": user_id,
            "jumlah": jumlah
        },
        timeout=10
    )

    return response.status_code


def catat_log(pesan):
    """Mencatat log melalui logging, bukan file lokal."""
    logger.info(pesan)


if __name__ == "__main__":
    # Konfigurasi database dibaca dari environment variable
    database_url = get_required_env("DATABASE_URL")

    # Tidak mencetak URL database karena dapat berisi kredensial
    logger.info("Konfigurasi database berhasil dibaca.")

    catat_log("Aplikasi dimulai")
