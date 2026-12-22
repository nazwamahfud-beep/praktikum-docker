# LAPORAN PRAKTIKUM CLOUD COMPUTING
## DOCKER VOLUME DAN NETWORK – PERTEMUAN 6

### Identitas Mahasiswa
- Nama: Selfester Johanes
- NIM: 24231005
- Program Studi: Sistem Informasi
- Fakultas: Sains dan Teknologi
- Universitas: Universitas Respati Yogyakarta
- Mata Kuliah: Cloud Computing

### 1. Tujuan Praktikum
- Memahami Docker Named Volume.
- Memahami penggunaan Bind Mount.
- Menyimpan data database menggunakan Docker Volume.
- Membuat Docker Network.
- Menghubungkan container MariaDB dan Adminer.

### 2. Hasil Praktikum

**A. Named Volume**

Berhasil membuat volume `data-web` dan menguji penyimpanan data website setelah container dibuat ulang.

**B. Bind Mount**

Berhasil menghubungkan folder `/root/situs` dengan container Nginx menggunakan Bind Mount dan menguji akses read-only.

**C. Database MariaDB**

Berhasil membuat database `kampus`, tabel `mahasiswa`, dan menyimpan data menggunakan volume `db-data`.

**D. Docker Network**

Berhasil membuat jaringan `jaringan-lab` dengan driver bridge dan menghubungkan container `api`.

**E. Adminer**

Berhasil menghubungkan Adminer dengan database MariaDB. Tabel mahasiswa berhasil menampilkan dua data:
- 24231005 – Selfester Johanes
- 24231006 – Nazwa

### 3. Kesimpulan
Docker Volume berfungsi untuk menyimpan data secara permanen, Bind Mount menghubungkan folder host dengan container, dan Docker Network memungkinkan komunikasi antarkontainer. Adminer mempermudah pengelolaan database MariaDB melalui browser.

### 4. Jawaban Evaluasi

**1. Kapan menggunakan Named Volume dan Bind Mount?**

Named Volume digunakan untuk penyimpanan data permanen, sedangkan Bind Mount digunakan untuk menghubungkan folder komputer host dengan container.

**2. Mengapa database menggunakan volume?**

Agar data database tetap tersimpan meskipun container dihapus atau dibuat ulang.

**3. Mengapa api-lama gagal diakses berdasarkan nama, sedangkan api berhasil?**

Karena jaringan bridge bawaan tidak menyediakan DNS internal untuk resolusi nama container seperti jaringan bridge buatan sendiri.

**4. Mengapa database tidak membuka port 3306 ke luar?**

Untuk mengurangi risiko akses langsung dari jaringan luar. Adminer dapat mengakses MariaDB melalui jaringan internal Docker.

**5. Mengapa password langsung dalam perintah berisiko?**

Karena password dapat terlihat dalam riwayat terminal atau daftar proses. Penggunaan secrets dan pengelolaan kredensial yang aman lebih disarankan.
