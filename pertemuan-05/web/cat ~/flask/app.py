cat ~/flask/app.py
from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def beranda():
    return (
        "<h1>Aplikasi Flask NIM 24231005</h1>"
        "<p>Versi 2</p>"
        f"<p>Dijalankan oleh container: {socket.gethostname()}</p>"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
