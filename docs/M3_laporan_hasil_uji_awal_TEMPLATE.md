# Laporan Singkat Hasil Uji Awal (Milestone 3)

> Template. Ganti semua teks dalam tanda [ ... ] dengan isi dari hasil kalian sendiri.
> Berkas dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.

**Kelompok:** [nama anggota dan NIM] · **Topik:** 5 – Perencana Rute Kurir UMKM · **Pekan:** 12 (M3)

## 1. Ringkasan
[2–3 kalimat: apa yang sudah berjalan pada prototipe versi 1, misalnya "UCS, A*(h1), A*(h2), dan Greedy berjalan pada S1–S7 dan menghasilkan rute valid".]

## 2. Cara menjalankan
Lihat bagian "Cara Menjalankan" pada `README.md`. Ringkasnya:

```bash
pip install -r requirements.txt
python -m src.run_experiments
pytest
```

## 3. Hasil uji awal per kasus
Tempel isi `results/hasil_uji_awal.md` (dibuat otomatis oleh `src.run_experiments`).

[tabel hasil: skenario, n, metode, biaya, selisih dari optimal, expanded, waktu, status berhasil/gagal]

Ringkasan: [x] dari [y] kasus berhasil. Kasus gagal (bila ada): [skenario, metode, penyebab].

## 4. Analisis singkat
- **Optimalitas:** [apakah UCS, A*(h1), A*(h2) selalu sama dengan biaya optimal? Bagaimana dengan Greedy: pada skenario mana lebih panjang, selisih berapa persen?]
- **Efisiensi:** [bandingkan jumlah expanded UCS, A*(h1), A*(h2), Greedy; heuristik mana yang paling menghemat?]
- **Kesesuaian dengan Tabel 7 dokumen M2:** [sama/beda; bila beda, jelaskan penyebabnya, misalnya aturan tie-breaking atau cara menghitung expanded.]

## 5. Kendala dan keputusan
[Kendala yang dihadapi dan keputusan yang diambil. Tulis apa adanya, termasuk bagian yang belum selesai.]

## 6. Rencana peran komponen LLM (untuk M4)
LLM hanya menyusun bahasa draf notifikasi dari rute dan ETA yang dihasilkan algoritma; tidak menghitung ETA. Keluaran divalidasi (angka cocok, ≤ 60 kata, tanpa alamat/telepon, menyebut nama pelanggan) dan memakai template statis bila gagal. Rincian: Bagian 5 dokumen M2. Rencana M4: [model/API yang dipilih, siapa yang mengerjakan, target tanggal].

## 7. Kontribusi anggota
| Anggota | Artefak / commit | Keterangan |
| --- | --- | --- |
| [Hafidz] | [mis. src/heuristics.py, src/search.py] | [apa yang dikerjakan sendiri] |
| [Arya] | [mis. data/, README, laporan ini] | [apa yang dikerjakan sendiri] |
