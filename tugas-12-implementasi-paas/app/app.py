"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Yencefran"


@app.route("/")
def index():
    # TODO 1: kembalikan response yang menampilkan NAMA_KELOMPOK dan
    # waktu server saat ini (datetime.datetime.now()).
    waktu_server = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Yencefran - PaaS</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f9;
                text-align: center;
                padding-top: 100px;
            }}
            .container {{
                background: white;
                padding: 35px;
                margin: auto;
                width: 60%;
                border-radius: 12px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #2563eb;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Yencefran - Implementasi PaaS</h1>
            <h2>Kelompok: {NAMA_KELOMPOK}</h2>
            <p>Waktu Server: {waktu_server}</p>
            <p>Aplikasi berhasil berjalan!</p>
        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    # TODO 2: kembalikan JSON status sehat, mis. {"status": "ok", "timestamp": ...}
    waktu_server = datetime.datetime.now().isoformat()
    return jsonify({
        "status": "ok", 
        "timestamp": waktu_server})


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
