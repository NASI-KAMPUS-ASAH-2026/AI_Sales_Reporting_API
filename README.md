 
# AI Sales Reporting

AI Sales Reporting merupakan layanan analisis laporan penjualan berbasis Artificial Intelligence yang dikembangkan untuk proyek **Nasi Kampus Samarinda**.

Layanan ini bertujuan membantu Admin memahami performa penjualan berdasarkan data transaksi, melalui ringkasan statistik dan perbandingan performa antarperiode.

---

## Data Sources & References

AI Sales Reporting menggunakan data transaksi penjualan yang disediakan oleh backend utama Nasi Kampus Samarinda sebagai sumber data untuk proses analisis laporan.

### A. Data Sources

| Source | Description | Usage |
|---|---|---|
| Internal Transaction Data | Data transaksi penjualan Nasi Kampus Samarinda yang diambil oleh backend utama dari database MySQL. | Sumber data untuk menghitung jumlah pesanan, produk terjual, pendapatan, dan pesanan dibatalkan. |
| Backend API | Data transaksi yang dikirimkan oleh backend utama melalui HTTP API. | Media komunikasi dan pertukaran data antara backend utama dan AI Sales Reporting. |
| Testing Data | Data transaksi yang digunakan dalam pengujian fungsi laporan. | Memvalidasi hasil perhitungan laporan bulanan, tahunan, dan perbandingan antarperiode. |

### B. Technology and Library References

| Technology / Library | Usage | Official Reference |
|---|---|---|
| Python | Bahasa pemrograman utama. | https://www.python.org/ |
| FastAPI | Framework untuk membangun REST API. | https://fastapi.tiangolo.com/ |
| Uvicorn | ASGI server untuk menjalankan aplikasi FastAPI. | https://www.uvicorn.org/ |
| Node.js | Runtime backend utama. | https://nodejs.org/ |
| Express.js | Framework backend utama. | https://expressjs.com/ |
| Prisma ORM | Pengelolaan akses database pada backend utama. | https://www.prisma.io/ |
| MySQL | Database penyimpanan transaksi utama. | https://www.mysql.com/ |

### C. Data Privacy and Usage

- Data transaksi diperoleh melalui backend utama Nasi Kampus Samarinda.
- AI Sales Reporting tidak mengakses database utama secara langsung.
- Data digunakan untuk menghasilkan ringkasan dan analisis laporan penjualan.
- Data pelanggan atau informasi sensitif tidak boleh digunakan di luar kebutuhan operasional dan pengujian yang telah diizinkan.
- Data pengujian harus menggunakan data dummy atau data yang telah dianonimkan apabila mengandung informasi pribadi.

**Note:** AI Sales Reporting tidak menggunakan dataset publik eksternal dalam implementasi yang didokumentasikan saat ini. Sumber utama data berasal dari sistem transaksi internal Nasi Kampus Samarinda.

---

## 1. Project Overview

AI Sales Reporting berjalan sebagai layanan terpisah menggunakan Python dan FastAPI.

Sistem menerima data penjualan dari backend utama, kemudian memproses data tersebut untuk menghasilkan informasi laporan yang lebih mudah dipahami.

### Tujuan Sistem

- Menghasilkan ringkasan laporan penjualan.
- Menghitung total pesanan.
- Menghitung total produk terjual.
- Menghitung total pendapatan.
- Mengidentifikasi jumlah pesanan yang dibatalkan.
- Membandingkan performa penjualan antarperiode.
- Mendukung analisis berdasarkan periode bulanan dan tahunan.

### Target Pengguna

Admin Nasi Kampus Samarinda.

---

## 2. Technology Stack

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman |
| FastAPI | Framework REST API |
| Uvicorn | ASGI server |
| Node.js / Express | Backend utama |
| Prisma ORM | Akses database backend |
| MySQL | Database utama |

---

## 3. System Architecture

AI Sales Reporting menggunakan arsitektur layanan terpisah (separate service).

Alur komunikasi sistem:

1. Admin meminta laporan penjualan melalui website.
2. Frontend mengirim permintaan ke backend utama.
3. Backend utama mengambil data transaksi dari database MySQL.
4. Backend mengirim data penjualan ke layanan AI Sales Reporting.
5. FastAPI memproses data dan menghasilkan hasil analisis.
6. Hasil analisis dikirim kembali ke backend utama.
7. Backend meneruskan hasil kepada frontend untuk ditampilkan kepada Admin.

### Architecture Flow

```text
ADMIN
  |
  v
FRONTEND WEBSITE
  |
  v
BACKEND NODE.JS / EXPRESS
  |
  v
DATABASE MYSQL
  |
  v
BACKEND NODE.JS / EXPRESS
  |
  | HTTP Request
  v
AI SALES REPORTING
(Python FastAPI)
  |
  v
DATA PROCESSING
  |
  v
ANALYSIS RESULT
  |
  v
BACKEND NODE.JS / EXPRESS
  |
  v
FRONTEND WEBSITE
  |
  v
ADMIN
```

**Catatan:** AI Sales Reporting tidak mengakses database utama secara langsung. Backend utama bertanggung jawab mengambil dan mengirimkan data transaksi.

---

## 4. Project Structure

```text
ai-sales-reporting/
│
├── main.py
├── sales_reporting.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

Keterangan:

| File | Deskripsi |
|---|---|
| `main.py` | Entry point aplikasi FastAPI dan pengaturan endpoint API. |
| `sales_reporting.py` | Modul pemrosesan dan analisis data penjualan. |
| `requirements.txt` | Daftar dependency Python yang diperlukan. |
| `.env` | Konfigurasi environment lokal. |
| `.env.example` | Template konfigurasi environment. |
| `.gitignore` | Daftar file yang tidak disertakan ke Git. |
| `README.md` | Dokumentasi project. |

---

## 5. Installation & Setup

### Prerequisites

Pastikan perangkat sudah memiliki:

- Python dengan versi yang kompatibel dengan dependency project.
- pip.
- Git.
- Code editor seperti Visual Studio Code.

### Step 1 — Clone Repository

```bash
git clone <REPOSITORY_URL>
```

Masuk ke folder project:

```bash
cd ai-sales-reporting
```

### Step 2 — Create Virtual Environment

```bash
python -m venv venv
```

Aktifkan virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

Pastikan seluruh dependency berhasil diinstal.

### Step 4 — Environment Configuration

Buat file `.env` berdasarkan `.env.example` apabila aplikasi membutuhkan konfigurasi environment.

Jangan mengunggah informasi rahasia ke repository publik.

---

## 6. Running Application

Jalankan layanan FastAPI menggunakan Uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Jika berhasil, layanan dapat diakses melalui:

```text
http://127.0.0.1:8000
```

Dokumentasi interaktif FastAPI:

```text
http://127.0.0.1:8000/docs
```

Gunakan halaman `/docs` untuk melihat endpoint, metode HTTP, parameter, dan format request yang benar-benar terdaftar di aplikasi.

---

## 7. API Integration

AI Sales Reporting berkomunikasi dengan backend utama melalui HTTP API.

### Service URL

Development:

```text
http://127.0.0.1:8000
```

Backend Fullstack dapat mengakses layanan melalui URL tersebut apabila berjalan pada mesin yang sama.

Jika berjalan pada mesin atau container berbeda, gunakan alamat host atau konfigurasi jaringan yang dapat dijangkau oleh backend.

### Integration Responsibilities

**Tanggung jawab AI Engineer:**
- Mengembangkan layanan AI Sales Reporting.
- Mengolah data laporan penjualan.
- Menghasilkan output analisis.
- Menyediakan dokumentasi API.
- Melakukan pengujian layanan AI.

**Tanggung jawab Fullstack Developer:**
- Mengambil data transaksi dari database.
- Mengirimkan data ke AI Sales Reporting.
- Menghubungkan endpoint AI dengan backend utama.
- Mengirimkan hasil analisis ke frontend.
- Menampilkan laporan pada dashboard Admin.

**Penting:** Nama endpoint, metode HTTP, dan struktur request harus mengikuti implementasi aktual di `main.py`, bukan berdasarkan asumsi dokumentasi ini.

---

## 8. Reporting Capabilities

AI Sales Reporting mendukung beberapa jenis periode laporan.

| Period Type | Deskripsi |
|---|---|
| Monthly | Laporan berdasarkan bulan dan tahun. |
| Yearly | Laporan berdasarkan tahun tertentu. |

### Report Summary

Hasil pemrosesan laporan mencakup:

| Field | Deskripsi |
|---|---|
| `total_orders` | Total pesanan. |
| `total_products_sold` | Total produk yang terjual. |
| `total_revenue` | Total pendapatan. |
| `canceled_orders` | Jumlah pesanan dibatalkan. |

### Period Comparison

Sistem juga menyediakan perbandingan antara periode saat ini dan periode sebelumnya.

Informasi perbandingan mencakup:
- Periode saat ini.
- Periode sebelumnya.
- Data statistik masing-masing periode.
- Perubahan performa penjualan.

---

## 9. Example API Response

Berikut contoh struktur respons laporan yang pernah digunakan dalam pengujian:

```json
{
  "period_type": "monthly",
  "period": "2026-12",
  "summary": {
    "total_orders": 1,
    "total_products_sold": 5,
    "total_revenue": 75000,
    "canceled_orders": 0
  },
  "comparison": {
    "current_period": "2026-12",
    "previous_period": "2026-11",
    "current": {
      "total_orders": 1,
      "total_products_sold": 5,
      "total_revenue": 75000,
      "canceled_orders": 0
    }
  }
}
```

**Catatan:** Contoh di atas merupakan ilustrasi berdasarkan hasil pengujian sebelumnya. Struktur lengkap dan nilai aktual harus mengikuti respons endpoint terbaru dari aplikasi.

---

## 10. Testing

Pengujian AI Sales Reporting dilakukan untuk memastikan layanan mampu memproses data penjualan, menghasilkan ringkasan laporan, serta membandingkan performa penjualan antarperiode dengan hasil yang sesuai.

### 10.1 Hasil Pengujian

| **Alur / aspek diuji** | **Skenario dan hasil diharapkan** | **Hasil aktual / bukti** | **Kendala / tindak lanjut** |
|---|---|---|---|
| FastAPI Service | Menjalankan layanan FastAPI dan memastikan service dapat diakses. | **Lulus.** FastAPI berhasil berjalan pada port `8000` dan siap menerima request API. | Tidak ditemukan kendala berarti. Service dapat dijalankan melalui Uvicorn. |
| Monthly Reporting | Mengirim data penjualan bulanan dan menghasilkan ringkasan laporan sesuai data input. | **Lulus.** API berhasil menghasilkan laporan bulanan dengan informasi jumlah pesanan, produk terjual, pendapatan, dan pesanan dibatalkan. | Tidak ditemukan kendala pada pemrosesan laporan bulanan. |
| Yearly Reporting | Mengirim data penjualan tahunan dan menghasilkan ringkasan laporan sesuai data input. | **Lulus.** API berhasil menghasilkan laporan tahunan berdasarkan data penjualan yang dikirimkan. | Tidak ditemukan kendala pada pemrosesan laporan tahunan. |
| Total Orders | Memastikan jumlah seluruh pesanan dihitung sesuai data transaksi. | **Lulus.** Jumlah pesanan berhasil ditampilkan sesuai data transaksi yang diproses. | Perlu memastikan filter status pesanan mengikuti ketentuan perhitungan yang disepakati dengan Fullstack. |
| Total Products Sold | Memastikan jumlah produk terjual dihitung sesuai kuantitas produk pada transaksi. | **Lulus.** Total produk terjual berhasil dihitung dan ditampilkan pada ringkasan laporan. | Perlu memastikan perhitungan kuantitas tidak memasukkan produk dari pesanan yang dibatalkan. |
| Total Revenue | Memastikan total pendapatan dihitung berdasarkan data transaksi. | **Lulus.** Total pendapatan berhasil diproses dan ditampilkan dalam format numerik. | Perlu memastikan ketentuan transaksi yang dihitung sebagai pendapatan konsisten dengan aturan bisnis. |
| Canceled Orders | Memastikan jumlah pesanan yang dibatalkan dihitung sesuai status transaksi. | **Lulus.** Jumlah pesanan dibatalkan berhasil ditampilkan pada ringkasan laporan. | Tidak ditemukan kendala pada pemrosesan data status pembatalan yang diuji. |
| Period Comparison | Membandingkan laporan periode saat ini dengan periode sebelumnya. | **Lulus.** API berhasil menghasilkan informasi periode saat ini dan periode sebelumnya beserta data ringkasan perbandingan. | Perlu memastikan data kedua periode tersedia agar hasil perbandingan tidak menyesatkan. |

### 10.2 Kesimpulan Pengujian

Berdasarkan pengujian yang dilakukan, evaluasi keberhasilan AI Sales Reporting ditentukan dari kesesuaian hasil pemrosesan dengan data input, ketepatan perhitungan statistik penjualan, serta keberhasilan komunikasi API.

Status akhir pengujian dan integrasi ditetapkan berdasarkan bukti pengujian aktual.

---

## 11. Important Notes

1. AI Sales Reporting berjalan sebagai service terpisah dari backend utama.
2. Layanan AI menggunakan port `8000` pada konfigurasi development yang digunakan.
3. Backend utama bertanggung jawab menyediakan data transaksi.
4. Layanan AI tidak bertanggung jawab membuat atau mengubah transaksi.
5. Struktur request dan response harus disepakati antara AI Engineer dan Fullstack Developer.
6. URL localhost hanya berlaku sesuai lingkungan jaringan tempat layanan berjalan.
7. Jangan memasukkan file `.env` atau informasi rahasia ke repository GitHub.

---

## 12. Permasalahan yang Diselesaikan

Dalam operasional UMKM Nasi Kampus Samarinda, pengelolaan dan pemantauan performa penjualan membutuhkan data transaksi yang dapat diolah menjadi informasi laporan secara terstruktur. Data pesanan yang tersimpan di sistem belum secara langsung memberikan gambaran menyeluruh mengenai performa penjualan, seperti jumlah pesanan, total produk terjual, pendapatan, dan jumlah pesanan yang dibatalkan.

Sebelum adanya layanan AI Sales Reporting, Owner perlu melihat dan memahami data transaksi untuk mengetahui kondisi penjualan serta membandingkan performa antarperiode. Proses tersebut berpotensi membutuhkan waktu lebih lama, terutama ketika Owner ingin mengevaluasi perubahan penjualan dari satu bulan ke bulan berikutnya atau membandingkan hasil penjualan tahunan.

Permasalahan yang ingin diselesaikan adalah belum tersedianya proses analisis dan penyajian ringkasan data penjualan secara terstruktur yang dapat membantu Admin memahami performa bisnis dengan lebih mudah.

Untuk mengatasi permasalahan tersebut, dikembangkan **AI Sales Reporting**, yaitu layanan analisis data penjualan berbasis Python dan FastAPI yang menerima data transaksi dari backend utama, kemudian mengolahnya menjadi ringkasan statistik dan perbandingan performa antarperiode.

Dengan adanya layanan ini, Owner Nasi Kampus Samarinda dapat memperoleh informasi penjualan bulanan maupun tahunan, meliputi total pesanan, total produk terjual, total pendapatan, jumlah pesanan dibatalkan, serta perbandingan dengan periode sebelumnya.

**Target Pengguna:** Owner Nasi Kampus Samarinda.

**Tujuan Penyelesaian Masalah:**
- Mempermudah Owner memahami performa penjualan.
- Mengurangi kebutuhan pengolahan dan perhitungan data transaksi secara manual.
- Menyediakan ringkasan statistik penjualan secara terstruktur.
- Membantu Owner membandingkan performa penjualan antarperiode.
- Mendukung pengambilan keputusan bisnis berdasarkan informasi transaksi.

## 13. Development Status

| Component | Status |
|---|---|
| FastAPI Service | Developed |
| Sales Reporting Module | Developed |
| Reporting Processing | Tested |
| Monthly Reporting | Tested |
| Yearly Reporting | Tested |
| Period Comparison | Tested |
| Backend Integration | Developed |
| Frontend Integration | Developed |
| End-to-End Testing | Tested |

Status di atas merupakan catatan berdasarkan tahapan pengerjaan yang telah dibahas, bukan hasil pemeriksaan ulang repository saat ini.

---

## 14. Contact & Project Responsibility

**Project:** Nasi Kampus Samarinda  
**Module:** AI Sales Reporting  
**Development Role:** AI Engineer  
**Main Service:** Python FastAPI  
**Service Port:** 8000

Dokumentasi ini menjadi acuan awal bagi AI Engineer dan Fullstack Developer dalam proses pengembangan dan integrasi AI Sales Reporting.

---

**End of Documentation**
