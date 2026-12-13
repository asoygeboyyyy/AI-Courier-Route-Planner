# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Heuristik h1 dan h2 (lihat Bagian 4 dokumen M2). Diimplementasikan pada Milestone 3.

Argumen:
    pos       : posisi kurir saat ini ("DEPOT" atau indeks titik 0..n-1)
    unvisited : frozenset indeks titik yang belum dikunjungi (U)
    coords    : dict {id: (x, y)} berisi "DEPOT" dan semua titik
"""


def h1(pos, unvisited, coords):
    """min jarak dari pos ke titik di U; jika U kosong: jarak ke depot (0 bila sudah di depot)."""
    raise NotImplementedError("TODO M3")


def h2(pos, unvisited, coords):
    """Bobot MST atas U + {pos, DEPOT}; 0 pada goal (U kosong dan pos == "DEPOT")."""
    raise NotImplementedError("TODO M3")
