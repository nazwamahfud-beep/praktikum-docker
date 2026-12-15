 cat ~/flask/Dockerfile
cat ~/flask/app.py
cat ~/flask/requirements.txt
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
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
flask
