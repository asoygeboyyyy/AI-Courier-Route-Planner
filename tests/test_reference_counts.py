# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Pembanding jumlah 'nodes expanded' dengan Tabel 7 dokumen M2 (sifatnya informatif).

Nilai Tabel 7 dihitung dengan aturan: explored set pada (posisi, U); expanded = state yang
diambil dari frontier dan diperluas (goal tidak dihitung); tie-breaking FIFO; penerus
dibangkitkan menurut indeks menaik. Jika implementasi kalian memakai aturan lain, selisih
di sini WAJAR; catat penyebabnya di laporan, jangan memaksa angkanya sama.
"""
import pytest

from src import heuristics, search
from src.data_loader import load_all

# skenario: (UCS, A*(h1), A*(h2), Greedy(h1))
TABEL_7 = {
    "S1": (13, 12, 7, 9),
    "S2": (81, 75, 13, 72),
    "S3": (193, 170, 30, 149),
    "S4": (1025, 912, 402, 650),
    "S5": (5121, 5000, 56, 3925),
    "S6": (1025, 909, 69, 770),
    "S7": (2, 2, 2, 2),
}
SKENARIO = {s.id: s for s in load_all("data")}
METODE = [
    ("UCS", lambda s: search.ucs(s)),
    ("A*(h1)", lambda s: search.astar(s, heuristics.h1)),
    ("A*(h2)", lambda s: search.astar(s, heuristics.h2)),
    ("Greedy(h1)", lambda s: search.greedy_best_first(s, heuristics.h1)),
]


@pytest.mark.parametrize("idx", range(4), ids=[m[0] for m in METODE])
@pytest.mark.parametrize("sid", sorted(TABEL_7))
def test_expanded_sesuai_tabel7(sid, idx):
    nama, fn = METODE[idx]
    try:
        r = fn(SKENARIO[sid])
    except NotImplementedError:
        pytest.skip("belum diimplementasikan")
    assert r.expanded == TABEL_7[sid][idx], f"{nama} pada {sid}: beda aturan hitung/tie-breaking?"
