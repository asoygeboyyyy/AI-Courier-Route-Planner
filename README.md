# 🛵 Perencana Rute Kurir UMKM (AI Route Planner)

> **Proyek Mini AI — Mata Kuliah Kecerdasan Artifisial (52336)**  
> Program Studi Ilmu Komputer, Universitas Pertamina

---

## 📌 Deskripsi Proyek
Aplikasi perencana rute pengiriman harian untuk kurir UMKM lokal. Sistem ini mengoptimalkan urutan kunjungan alamat pengiriman untuk meminimalkan jarak tempuh dan waktu perjalanan, serta mengintegrasikan LLM untuk merancang notifikasi status pengiriman dan estimasi waktu tiba (ETA) ke pelanggan secara otomatis.

---

## 👥 Anggota Kelompok & Pembagian Peran
* **Muhammad Hafidz Al Ahad** (NIM: 105225007) — *Project Lead & Algorithm Engineer*
  * Formulasi *state space* dan perancangan fungsi heuristik.
  * Implementasi algoritma pencarian inti ($A^*$ Search & Greedy Best-First Search).
  * Manajemen repositori Git dan kontrol alur milestone proyek.

* **[Nama Temen Kelompok]** (NIM: [NIM Temen Kelompok]) — *LLM Engineer, Data, Evaluation, Ethics & Documentation*
  * Integrasi API Generative AI / LLM dan *prompt engineering* untuk generator notifikasi pelanggan.
  * Penyusunan skenario data uji lokasi dan eksekusi pengujian metrik rute.
  * Evaluasi etika (beban kerja kurir & privasi lokasi) serta penyusunan dokumentasi laporan.

---

## 🛠️ Teknik AI yang Digunakan
1. **Algoritma Pencarian Inti:** 
   * $A^*$ Search (menggunakan *path cost* $g(n)$ dan heuristik $h(n)$).
   * Greedy Best-First Search (sebagai *baseline* pembanding).
2. **Fungsi Heuristik:** *Euclidean Distance* $\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$ antar titik lokasi.
3. **Generative AI / LLM:** Pembangkit pesan teks notifikasi WhatsApp/SMS otomatis berisi update posisi kurir dan ETA.

---

## 📐 Pemodelan Agen (PEAS)
* **Performance Measure:** Minimasi total jarak tempuh (*path cost*), efisiensi *node* diekspansi, dan kejelasan pesan notifikasi LLM.
* **Environment:** Graf matriks koordinat 2D depot toko dan titik pengiriman pelanggan.
* **Actuators:** Modul penentu urutan rute dan generator draf notifikasi LLM.
* **Sensors:** Masukan koordinat lokasi pengiriman dan daftar status alamat.

---

## 📁 Struktur Repositori
```text
├── docs/               # Berkas proposal dan dokumentasi proyek
├── src/                # Kode sumber algoritma (A*, Greedy, Prompt LLM)
├── data/               # Scenario data uji koordinat/graf lokasi
├── README.md           # Informasi umum proyek
└── requirements.txt    # Dependensi library Python
