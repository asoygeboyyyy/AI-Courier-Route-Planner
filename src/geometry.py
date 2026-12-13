# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Geometri dasar: jarak Euclidean dan matriks jarak. (Diimplementasikan pada Milestone 3.)"""

# Konvensi: koordinat berupa dict {id: (x, y)} dengan kunci "DEPOT" untuk depot
# dan 0..n-1 untuk titik pengiriman D1..Dn.


def euclid(a, b):
    """Jarak Euclidean antara dua titik (x, y)."""
    raise NotImplementedError("TODO M3")


def distance_matrix(coords):
    """Kembalikan dict jarak untuk semua pasangan kunci pada coords."""
    raise NotImplementedError("TODO M3")
