# Laporan Singkat Hasil Uji Awal (Milestone 3)

> Berkas ini dibuat dengan bantuan AI (Claude) dari hasil `results/hasil_uji_awal.csv`; lihat Lampiran A dokumen M2.

**Kelompok:** Muhammad Hafidz Al Ahad (105225007) dan Muhammad Arya Faadhilah (105225002) · **Topik:** 5 – Perencana Rute Kurir UMKM · **Pekan:** 12 (M3)

## 1. Ringkasan
Prototipe versi 1 berjalan: UCS, A*(h1), A*(h2), dan Greedy Best-First(h1) dijalankan pada skenario S1–S7 (28 kombinasi). Hasil: **28 dari 28 kasus berstatus berhasil** (rute valid; untuk UCS dan A* biaya sama dengan optimal acuan). Pengujian otomatis (`pytest`) lolos seluruhnya (99 pengujian).

## 2. Cara menjalankan
Lihat bagian "Cara Menjalankan" pada `README.md`. Ringkasnya, dari root repositori:

```bash
pip install -r requirements.txt
python -m src.run_experiments
python -m pytest
```

(Di Windows dengan beberapa instalasi Python, gunakan `py` sebagai pengganti `python`.)

## 3. Hasil uji awal per kasus
Dihasilkan otomatis oleh `src.run_experiments` (`results/hasil_uji_awal.csv` dan `.md`). Waktu eksekusi bergantung pada perangkat.

| Skenario | n | Metode | Biaya (km) | Selisih dari optimal (%) | Expanded | Waktu (ms) | Status |
|---|---|---|---|---|---|---|---|
| S1 | 3 | UCS | 8.0 | 0.0 | 13 | 0.19 | berhasil |
| S1 | 3 | A*(h1) | 8.0 | 0.0 | 12 | 0.14 | berhasil |
| S1 | 3 | A*(h2) | 8.0 | 0.0 | 7 | 0.17 | berhasil |
| S1 | 3 | Greedy(h1) | 8.0 | 0.0 | 9 | 0.09 | berhasil |
| S2 | 5 | UCS | 18.659 | 0.0 | 81 | 0.56 | berhasil |
| S2 | 5 | A*(h1) | 18.659 | 0.0 | 75 | 0.51 | berhasil |
| S2 | 5 | A*(h2) | 18.659 | 0.0 | 13 | 0.33 | berhasil |
| S2 | 5 | Greedy(h1) | 20.735 | 11.1 | 72 | 0.78 | berhasil |
| S3 | 6 | UCS | 27.641 | 0.0 | 193 | 1.03 | berhasil |
| S3 | 6 | A*(h1) | 27.641 | 0.0 | 170 | 1.84 | berhasil |
| S3 | 6 | A*(h2) | 27.641 | 0.0 | 30 | 0.84 | berhasil |
| S3 | 6 | Greedy(h1) | 29.832 | 7.9 | 149 | 1.38 | berhasil |
| S4 | 8 | UCS | 46.0 | 0.0 | 1025 | 12.31 | berhasil |
| S4 | 8 | A*(h1) | 46.0 | 0.0 | 912 | 15.75 | berhasil |
| S4 | 8 | A*(h2) | 46.0 | 0.0 | 402 | 17.81 | berhasil |
| S4 | 8 | Greedy(h1) | 58.0 | 26.1 | 650 | 9.25 | berhasil |
| S5 | 10 | UCS | 34.629 | 0.0 | 5121 | 125.15 | berhasil |
| S5 | 10 | A*(h1) | 34.629 | 0.0 | 5000 | 129.58 | berhasil |
| S5 | 10 | A*(h2) | 34.629 | 0.0 | 56 | 6.45 | berhasil |
| S5 | 10 | Greedy(h1) | 42.919 | 23.9 | 3925 | 89.74 | berhasil |
| S6 | 8 | UCS | 36.605 | 0.0 | 1025 | 10.32 | berhasil |
| S6 | 8 | A*(h1) | 36.605 | 0.0 | 909 | 15.05 | berhasil |
| S6 | 8 | A*(h2) | 36.605 | 0.0 | 69 | 6.27 | berhasil |
| S6 | 8 | Greedy(h1) | 36.605 | 0.0 | 770 | 13.95 | berhasil |
| S7 | 1 | UCS | 10.0 | 0.0 | 2 | 0.02 | berhasil |
| S7 | 1 | A*(h1) | 10.0 | 0.0 | 2 | 0.02 | berhasil |
| S7 | 1 | A*(h2) | 10.0 | 0.0 | 2 | 0.02 | berhasil |
| S7 | 1 | Greedy(h1) | 10.0 | 0.0 | 2 | 0.01 | berhasil |

Status "berhasil" berarti rute valid (mulai dan berakhir di depot, setiap titik tepat sekali), biaya sama dengan jumlah jarak rute, dan untuk UCS/A* biaya sama dengan biaya optimal acuan. Pada Greedy, "berhasil" hanya berarti rute valid; selisih dari optimal dilaporkan terpisah. Tidak ada kasus gagal.

## 4. Analisis singkat
- **Optimalitas:** UCS, A*(h1), dan A*(h2) menghasilkan biaya yang sama dengan biaya optimal acuan pada 7 dari 7 skenario. Greedy(h1) menghasilkan rute valid pada semua skenario, tetapi lebih panjang dari optimal pada 4 skenario: S2 (+11.1%), S3 (+7.9%), S4 (+26.1%), S5 (+23.9%); pada skenario lain selisihnya 0%.
- **Efisiensi:** Pada semua skenario berlaku A*(h2) ≤ A*(h1) ≤ UCS dalam jumlah *expanded*. Contoh S5 (n = 10): UCS 5121, A*(h1) 5000, A*(h2) 56, Greedy(h1) 3925. A*(h1) hanya sedikit lebih hemat dari UCS, sedangkan A*(h2) jauh lebih hemat.
- **Kesesuaian dengan Tabel 7 dokumen M2:** jumlah *expanded* hasil implementasi sama dengan Tabel 7 pada seluruh 28 kombinasi skenario dan metode (diperiksa oleh `tests/test_reference_counts.py`, seluruh pengujian lolos).

## 5. Kendala dan keputusan
- Laptop salah satu anggota (Arya) mengalami kendala, sehingga commit pada milestone ini dilakukan oleh satu akun. Pembagian pekerjaan yang sebenarnya dicatat pada bagian 7.
- Pada perangkat pengembangan terdapat dua instalasi Python sehingga `pytest` tidak ditemukan oleh perintah `python`; diselesaikan dengan memakai `py`.
- Kode M3 (`src/heuristics.py`, `src/search.py`, pemuat data, *runner*, dan pengujian) dibuat dengan bantuan AI, lalu dijalankan dan diverifikasi dengan pengujian otomatis; lihat Lampiran A dokumen M2.
- Belum dikerjakan (rencana M4): komponen LLM (`src/llm/`), `src/geometry.py`, dan `src/reference.py` masih kerangka; skenario diperluas menjadi 21.

## 6. Rencana peran komponen LLM (untuk M4)
LLM hanya menyusun bahasa draf notifikasi dari rute dan ETA yang dihasilkan algoritma; tidak menghitung ETA. Keluaran divalidasi (angka cocok, ≤ 60 kata, tanpa alamat/telepon, menyebut nama pelanggan) dan memakai template statis bila gagal. Rincian: Bagian 5 dokumen M2. Rencana M4: integrasi API LLM, validator, dan evaluasi pesan terhadap *baseline* template.

## 7. Kontribusi anggota
| Anggota | Artefak / commit | Keterangan |
| --- | --- | --- |
| Hafidz | `src/heuristics.py`, `src/search.py`, `src/data_loader.py`, `src/run_experiments.py`, `tests/`, `data/`, `results/`, `docs/`, `README.md` | Menjalankan, menguji, dan meng-commit kode (dibuat dengan bantuan AI); menyusun laporan ini |
| Arya | Belum ada commit pada milestone ini | Belum ada commit pada milestone ini karena kendala perangkat; akan berkontribusi pada M4 (komponen LLM, data uji tambahan, evaluasi) |