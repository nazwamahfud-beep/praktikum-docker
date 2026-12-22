# LAPORAN PRAKTIKUM CLOUD COMPUTING
## Pertemuan 7 - Docker Compose

### Identitas Mahasiswa
- Nama: Selfester Johanes
- NIM: 24231005
- Program Studi: Sistem Informasi
- Universitas: Universitas Respati Yogyakarta

### A. Tujuan Praktikum
1. Memahami penggunaan Docker Compose.
2. Menjalankan WordPress dan MariaDB menggunakan Docker Compose.
3. Memahami penggunaan Docker Volume untuk menyimpan data.
4. Membuat aplikasi Flask yang terhubung dengan Redis.
5. Menguji persistensi data dan proses build ulang container.

### B. Hasil Praktikum

#### 1. WordPress dan MariaDB
WordPress berhasil dijalankan menggunakan Docker Compose dengan MariaDB sebagai database. Website berhasil diakses melalui port 8080 dan postingan praktikum berhasil dibuat.

#### 2. Pengujian Docker Volume
Setelah menjalankan docker compose down dan up kembali, postingan WordPress tetap tersimpan. Hal ini menunjukkan bahwa Docker Volume mempertahankan data meskipun container dihentikan.

#### 3. Pengujian Penghapusan Volume
Perintah docker compose down -v digunakan untuk menghapus container sekaligus volume. Setelah dijalankan kembali, WordPress menampilkan halaman instalasi awal.

#### 4. Flask dan Redis
Aplikasi Flask berhasil dijalankan melalui port 5000 dan terhubung dengan Redis. Jumlah kunjungan berhasil bertambah setiap kali halaman dibuka.

#### 5. Pengujian Build Ulang
Aplikasi berhasil diubah menjadi versi 2. Setelah build ulang, tulisan berubah menjadi Penghitung kunjungan v2 dan jumlah kunjungan tetap tersimpan.

### C. Jawaban Evaluasi

1. Perintah docker run dapat digunakan untuk menjalankan MariaDB dengan menentukan image, nama container, environment variable, dan volume. Docker Compose memiliki kelebihan berupa pengaturan beberapa service, network, volume, dan konfigurasi dalam satu file YAML.

2. WordPress menggunakan nama service db sebagai hostname karena Docker Compose menyediakan DNS internal sehingga container dapat saling berkomunikasi menggunakan nama service.

3. docker compose down menghentikan dan menghapus container serta network, tetapi volume tetap ada. Sedangkan docker compose down -v juga menghapus volume. Perintah down -v lebih berbahaya di lingkungan produksi karena dapat menghapus data database secara permanen.

4. Password disimpan dalam file .env agar konfigurasi rahasia terpisah dari kode program. File .env tidak boleh diunggah ke GitHub. Yang diunggah adalah .env.example tanpa password asli.

5. Ketika app.py berubah, Docker membangun ulang image service web karena file tersebut digunakan dalam proses build. Service Redis tidak perlu dibangun ulang karena konfigurasinya tidak berubah. Hal ini membuat proses lebih efisien.

### D. Kesimpulan
Praktikum ini memberikan pemahaman mengenai penggunaan Docker Compose untuk menjalankan beberapa container dalam satu aplikasi. Docker Volume membantu mempertahankan data, sedangkan Redis dapat digunakan untuk menyimpan jumlah kunjungan aplikasi Flask secara persisten.

### E. Struktur Folder
- wordpress/compose.yaml
- wordpress/.env.example
- counter/compose.yaml
- counter/Dockerfile
- counter/app.py
- counter/requirements.txt
- riwayat.txt
- README.md

### F. Dokumentasi Screenshot
Tambahkan screenshot bukti praktikum pada bagian ini:
1. Tampilan postingan WordPress.
2. WordPress setelah down dan up.
3. Halaman instalasi WordPress setelah down -v.
4. Aplikasi Flask pada port 5000.
5. Hasil redis-cli get kunjungan.
6. Aplikasi Flask versi 2 setelah build ulang.
