# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Memeriksa format skenario S1-S7 dan kecocokan nilai acuan dengan biaya optimal eksak."""
import glob
import json
import os

import pytest

from tests.ref_dp import optimal_cost

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
FILES = sorted(glob.glob(os.path.join(DATA_DIR, "S*.json")))


def test_ada_tujuh_skenario():
    assert len(FILES) == 7


@pytest.mark.parametrize("path", FILES)
def test_format_dan_batasan(path):
    s = json.load(open(path, encoding="utf-8"))
    assert s["satuan_koordinat"] == "km"
    assert s["kecepatan_kmh"] == 20
    assert (s["depot"]["x"], s["depot"]["y"]) == (0.0, 0.0)
    titik = s["titik"]
    assert 1 <= len(titik) <= 10                      # batasan n <= 10
    assert [t["id"] for t in titik] == [f"D{i+1}" for i in range(len(titik))]
    for t in titik:
        assert isinstance(t["x"], (int, float)) and isinstance(t["y"], (int, float))
        assert t["nama_pelanggan"].startswith("Pelanggan ")  # data dummy


@pytest.mark.parametrize("path", FILES)
def test_acuan_optimal_sesuai_held_karp(path):
    s = json.load(open(path, encoding="utf-8"))
    pts = [(t["x"], t["y"]) for t in s["titik"]]
    opt = optimal_cost((s["depot"]["x"], s["depot"]["y"]), pts)
    assert abs(opt - s["acuan_awal"]["biaya_optimal_km"]) < 1e-3
