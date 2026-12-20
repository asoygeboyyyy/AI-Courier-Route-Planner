# 🛵 Perencana Rute Kurir UMKM (AI Route Planner)

> **Proyek Mini AI — Mata Kuliah Kecerdasan Artifisial (52336)**
> Program Studi Ilmu Komputer, Universitas Pertamina · Semester Ganjil 2026/2027
> Dosen Pengampu: Ade Irawan, Ph.D.

---

## 📌 Deskripsi Proyek

Perencana rute pengiriman harian untuk kurir UMKM lokal. Sistem menentukan urutan kunjungan alamat pengiriman **dari depot dan kembali ke depot** dengan total jarak minimum, memakai pencarian ruang keadaan: $A^{*}$ (teknik inti), dibandingkan dengan Greedy Best-First Search dan Uniform-Cost Search (UCS). Hasil rute dan estimasi waktu tiba (ETA) kemudian dipakai LLM untuk menyusun **draf** pesan notifikasi yang ramah untuk pelanggan.

**Pengguna sasaran:** kurir pengiriman mandiri UMKM dan pemilik usaha UMKM lokal.

**Tujuan:**
- Mengimplementasikan $A^{*}$, Greedy Best-First Search, dan UCS pada ruang keadaan rute kurir.
- Membandingkan kinerja berdasarkan total jarak (*path cost*), jumlah simpul diekspansi (*nodes expanded*), dan waktu.
- Mengintegrasikan LLM untuk draf notifikasi status pengiriman dan ETA.

---

## 👥 Anggota Kelompok & Peran

* **Muhammad Hafidz Al Ahad** (NIM: 105225007) — *Project Lead & Algorithm Engineer*
  * *State space*, PEAS, heuristik, dan implementasi algoritma pencarian inti.
  * Manajemen repositori Git dan kontrol alur milestone.
* **Muhammad Arya Faadhilah** (NIM: 105225002) — *LLM Engineer, Data, Evaluation, Ethics & Documentation*
  * Integrasi LLM dan *prompt engineering* untuk draf notifikasi.
  * Skenario data uji dan eksekusi pengujian metrik rute.
  * Evaluasi etika (beban kerja kurir dan privasi data pelanggan) serta dokumentasi/README.

---

## 🧩 Formulasi Masalah

| Komponen | Definisi |
| --- | --- |
| **State** | (posisi kurir $c$, himpunan titik belum dikunjungi $U$) |
| **Initial State** | Kurir di depot, $U=\{D_1,\dots,D_n\}$ |
| **Actions** | Pilih $D_i \in U$ sebagai tujuan berikutnya; jika $U=\varnothing$, satu-satunya aksi adalah kembali ke depot |
| **Goal Test** | $U=\varnothing$ dan kurir telah kembali ke depot |
| **Path Cost** $g(n)$ | Total jarak Euclidean akumulatif (km) dari depot |
| **Pencarian** | *Graph search* dengan *explored set* pada kunci $(c, U)$; jumlah state maksimum $n\cdot 2^{n-1}+2$ |

### Heuristik

* **h1** (dari proposal M1): jarak garis lurus ke titik terdekat yang belum dikunjungi.

  $$h_1(n)=\min_{D_i \in U} d(c, D_i)$$

  Jika $U=\varnothing$ dan kurir belum di depot, $h_1(n)=d(c,\text{depot})$; pada goal, $h_1(n)=0$.
* **h2** (usulan penguat pada M2): bobot *minimum spanning tree* dari $U \cup \{c, \text{depot}\}$.

Keduanya *admissible* dan *consistent*; buktinya ada pada Bagian 4 dokumen M2 (`docs/`).

---

## 🚧 Batasan Masalah

- Satu kurir dan satu depot; $n \le 10$ titik per sesi.
- Tanpa *time window* dan batas kapasitas muatan.
- Koordinat sintetis 2D dengan jarak Euclidean; kecepatan kurir konstan (20 km/jam) untuk menghitung ETA.
- Data pelanggan berupa **data dummy/anonim**; tidak ada data pribadi yang dikirim ke layanan AI pihak ketiga.
- Keluaran LLM berupa **draf pesan**, bukan pengiriman nyata.

---

## 🤖 Komponen LLM

LLM hanya menyusun bahasa pesan; **rute dan ETA selalu dari algoritma**. Masukan LLM tidak memuat koordinat atau alamat. Keluaran divalidasi (angka/ETA cocok, ≤ 60 kata, tanpa alamat/telepon, menyebut nama pelanggan); bila gagal setelah 2 kali *retry*, dipakai template statis. Rincian ada pada Bagian 5 dokumen M2.

---

## 🧪 Skenario Uji

Skenario tersimpan sebagai JSON di `data/` (koordinat dalam km; depot di (0, 0)).

| ID | n | Pola |
| --- | --- | --- |
| S1 | 3 | Persegi sederhana (*sanity check*) |
| S2 | 5 | Acak seragam (seed 7) |
| S3 | 6 | Dua klaster |
| S4 | 8 | Kolinear |
| S5 | 10 | Acak seragam (seed 42), batas atas $n$ |
| S6 | 8 | Melingkar (banyak jarak seri) |
| S7 | 1 | Kasus tepi |

Kolom `acuan_awal.biaya_optimal_km` pada tiap berkas adalah nilai acuan dari skrip verifikasi awal; implementasi harus mereproduksinya. Skenario akan diperluas menjadi 21 pada Milestone 4.

---

## 📁 Struktur Repositori

```text
├── docs/               # Proposal M1, dokumen rancangan M2, dan laporan hasil uji awal M3
├── data/               # Skenario uji S1–S7 (JSON)
├── results/            # Hasil uji awal (CSV dan Markdown), dibuat oleh src.run_experiments
├── src/                # Heuristik, pencarian, pemuat data, runner (geometry.py dan reference.py masih kerangka)
│   └── llm/            # Kerangka Milestone 4: prompt builder, validator, dan fallback
├── tests/              # Pengujian data, heuristik, dan pencarian
├── README.md           # Informasi umum proyek
└── requirements.txt    # Dependensi Python
```

---

## ▶️ Cara Menjalankan

Prasyarat: Python 3.10+. Jalankan semua perintah dari **root repositori**. (Di Windows dengan beberapa instalasi Python, gunakan `py` sebagai pengganti `python`.)

```bash
# 1) pasang dependensi
pip install -r requirements.txt

# 2) jalankan semua metode (UCS, A*(h1), A*(h2), Greedy(h1)) pada semua skenario di data/
python -m src.run_experiments
#    hasil: results/hasil_uji_awal.csv dan results/hasil_uji_awal.md

# 3) jalankan seluruh pengujian
python -m pytest
```

Kolom `status` pada hasil bernilai `berhasil`, `gagal`, atau `belum diimplementasikan`. Hasil yang diharapkan: `28/28 kasus berhasil` dan `99 passed`.

**Contoh keluaran** (`python -m src.run_experiments`):

```text
28/28 kasus berhasil. Hasil: results/hasil_uji_awal.csv
 S1 UCS         berhasil                 biaya=8.0 expanded=13
 S1 A*(h1)      berhasil                 biaya=8.0 expanded=12
 S1 A*(h2)      berhasil                 biaya=8.0 expanded=7
 S1 Greedy(h1)  berhasil                 biaya=8.0 expanded=9
 S2 UCS         berhasil                 biaya=18.659 expanded=81
 S2 A*(h1)      berhasil                 biaya=18.659 expanded=75
...
```

Konfigurasi LLM (kunci API lewat variabel lingkungan, tidak di-*commit*) dan contoh keluaran pesan akan ditambahkan pada Milestone 4.

---

## 🗓️ Status Proyek

- [x] **M1** — Proposal dan pembuatan repositori
- [x] **M2** — Dokumen rancangan (arsitektur, pemilihan teknik, bukti *admissibility*, rancangan LLM, skenario S1–S7, metrik dan *baseline*)
- [x] **M3** — Prototipe berjalan pada S1–S7 (28 kombinasi skenario dan metode), hasil uji awal di `results/` dan `docs/`
- [ ] **M4** — Integrasi LLM, evaluasi (minimal 20 kasus uji), dan analisis etika
- [ ] **M5** — Presentasi, laporan akhir, dan repositori final

---

## 📝 Penggunaan AI

Penggunaan asisten AI generatif dinyatakan pada **Lampiran A** dokumen M2 (`docs/`). Berkas yang dibuat dengan bantuan AI diberi keterangan pada komentar di bagian atas berkas tersebut.
