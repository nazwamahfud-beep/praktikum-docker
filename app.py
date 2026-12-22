import socket
from flask import Flask
from redis import Redis

app = Flask(__name__)
redis = Redis(host="redis", port=6379)

@app.route("/")
def beranda():
    jumlah = redis.incr("kunjungan")
    return (
        "<h1>Penghitung kunjungan v2 - NIM 24231005</h1>"
        f"<p>Halaman ini sudah dibuka {jumlah} kali.</p>"
        f"<p>Dilayani oleh container {socket.gethostname()}</p>"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
