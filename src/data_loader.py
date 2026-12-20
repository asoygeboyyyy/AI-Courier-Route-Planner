# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Pemuat skenario JSON dari folder data/ menjadi objek Scenario."""
import glob
import json
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    id: str
    deskripsi: str
    coords: dict            # {"DEPOT": (x, y), 0: (x, y), ..., n-1: (x, y)}  (km)
    n: int
    speed_kmh: float
    acuan_optimal: float    # biaya optimal acuan (km), dari acuan_awal pada JSON


def load_scenario(path):
    with open(path, encoding="utf-8") as f:
        s = json.load(f)
    coords = {"DEPOT": (float(s["depot"]["x"]), float(s["depot"]["y"]))}
    for i, t in enumerate(s["titik"]):
        coords[i] = (float(t["x"]), float(t["y"]))
    return Scenario(
        id=s["id"],
        deskripsi=s.get("deskripsi", ""),
        coords=coords,
        n=len(s["titik"]),
        speed_kmh=float(s["kecepatan_kmh"]),
        acuan_optimal=float(s["acuan_awal"]["biaya_optimal_km"]),
    )


def load_all(data_dir="data"):
    paths = sorted(glob.glob(os.path.join(data_dir, "S*.json")))
    return [load_scenario(p) for p in paths]
