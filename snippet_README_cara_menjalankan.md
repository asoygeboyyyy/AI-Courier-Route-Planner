## ▶️ Cara Menjalankan

Prasyarat: Python 3.10+.

```bash
# 1) pasang dependensi
pip install -r requirements.txt

# 2) jalankan semua metode (UCS, A*(h1), A*(h2), Greedy) pada semua skenario di data/
python -m src.run_experiments
#    hasil: results/hasil_uji_awal.csv dan results/hasil_uji_awal.md

# 3) jalankan pengujian
pytest
```

Jalankan perintah dari **root repositori**. Skenario ada di `data/` (S1–S7, JSON). Kolom `status` pada hasil bernilai `berhasil`, `gagal`, atau `belum diimplementasikan`.

**Contoh keluaran** (isi dengan hasil nyata setelah prototipe berjalan):

```text
[tempel beberapa baris keluaran python -m src.run_experiments]
```
