# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Menjalankan semua metode pada semua skenario dan menulis hasil uji awal.

Pemakaian (dari root repo):
    python -m src.run_experiments            # baca data/, tulis results/
    python -m src.run_experiments --data data --out results

Keluaran: results/hasil_uji_awal.csv dan results/hasil_uji_awal.md
(status per kasus: berhasil / gagal / belum diimplementasikan).
"""
import argparse
import csv
import math
import os
import time

from src import heuristics, search
from src.data_loader import load_all

METODE = [
    ("UCS", lambda s: search.ucs(s), True),
    ("A*(h1)", lambda s: search.astar(s, heuristics.h1), True),
    ("A*(h2)", lambda s: search.astar(s, heuristics.h2), True),
    ("Greedy(h1)", lambda s: search.greedy_best_first(s, heuristics.h1), False),
]  # (nama, fungsi, harus_optimal)


def _rute_valid(s, route):
    return (
        len(route) == s.n + 2
        and route[0] == "DEPOT"
        and route[-1] == "DEPOT"
        and sorted(route[1:-1]) == list(range(s.n))
    )


def _biaya_rute(s, route):
    return sum(math.dist(s.coords[a], s.coords[b]) for a, b in zip(route, route[1:]))


def jalankan(data_dir="data"):
    baris = []
    for s in load_all(data_dir):
        for nama, fn, harus_optimal in METODE:
            r = {"skenario": s.id, "n": s.n, "metode": nama,
                 "biaya_km": "", "biaya_optimal_km": s.acuan_optimal, "selisih_persen": "",
                 "expanded": "", "generated": "", "waktu_ms": "", "status": "", "catatan": ""}
            try:
                t0 = time.perf_counter()
                res = fn(s)
                ms = (time.perf_counter() - t0) * 1000
            except NotImplementedError:
                r["status"] = "belum diimplementasikan"
                baris.append(r)
                continue
            except Exception as e:  # noqa: BLE001 - dicatat sebagai kegagalan kasus
                r["status"] = "gagal"
                r["catatan"] = f"{type(e).__name__}: {e}"
                baris.append(r)
                continue
            r.update({"biaya_km": round(res.cost, 3), "expanded": res.expanded,
                      "generated": res.generated, "waktu_ms": round(ms, 2)})
            r["selisih_persen"] = round((res.cost - s.acuan_optimal) / s.acuan_optimal * 100, 1)
            masalah = []
            if not _rute_valid(s, res.route):
                masalah.append("rute tidak valid")
            elif abs(_biaya_rute(s, res.route) - res.cost) > 1e-6:
                masalah.append("biaya tidak sama dengan jumlah jarak rute")
            if harus_optimal and abs(res.cost - s.acuan_optimal) > 1e-3:
                masalah.append("biaya tidak optimal")
            r["status"] = "gagal" if masalah else "berhasil"
            r["catatan"] = "; ".join(masalah)
            baris.append(r)
    return baris


def tulis(baris, out_dir="results"):
    os.makedirs(out_dir, exist_ok=True)
    kolom = list(baris[0].keys())
    with open(os.path.join(out_dir, "hasil_uji_awal.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=kolom)
        w.writeheader()
        w.writerows(baris)
    with open(os.path.join(out_dir, "hasil_uji_awal.md"), "w", encoding="utf-8") as f:
        f.write("| " + " | ".join(kolom) + " |\n")
        f.write("|" + "|".join(["---"] * len(kolom)) + "|\n")
        for b in baris:
            f.write("| " + " | ".join(str(b[k]) for k in kolom) + " |\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    baris = jalankan(a.data)
    tulis(baris, a.out)
    ok = sum(b["status"] == "berhasil" for b in baris)
    print(f"{ok}/{len(baris)} kasus berhasil. Hasil: {a.out}/hasil_uji_awal.csv")
    for b in baris:
        print(f"{b['skenario']:>3} {b['metode']:<11} {b['status']:<24} biaya={b['biaya_km']} expanded={b['expanded']}")


if __name__ == "__main__":
    main()
