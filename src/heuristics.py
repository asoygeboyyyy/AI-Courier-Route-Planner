# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Heuristik h1 dan h2 (lihat Bagian 4 dokumen M2).

Argumen:
    pos       : posisi kurir saat ini ("DEPOT" atau indeks titik 0..n-1)
    unvisited : frozenset indeks titik yang belum dikunjungi (U)
    coords    : dict {id: (x, y)} berisi "DEPOT" dan semua titik
"""
from math import dist


def h1(pos, unvisited, coords):
    """Jarak ke titik terdekat yang belum dikunjungi (admissible dan consistent)."""
    if unvisited:
        return min(dist(coords[pos], coords[j]) for j in unvisited)
    if pos == "DEPOT":
        return 0.0
    return dist(coords[pos], coords["DEPOT"])


def _mst(nodes, coords):
    """Bobot minimum spanning tree (algoritma Prim) atas kumpulan simpul."""
    nodes = list(nodes)
    if len(nodes) <= 1:
        return 0.0
    # jarak terdekat tiap simpul ke pohon yang sudah terbentuk (awalnya hanya simpul pertama)
    terdekat = {v: dist(coords[nodes[0]], coords[v]) for v in nodes[1:]}
    total = 0.0
    while terdekat:
        v = min(terdekat, key=terdekat.get)  # simpul di luar pohon yang paling dekat ke pohon
        total += terdekat.pop(v)             # sambungkan ke pohon, tambahkan bobot sisinya
        for u in terdekat:                   # perbarui: mungkin v lebih dekat ke u
            terdekat[u] = min(terdekat[u], dist(coords[v], coords[u]))
    return total


def h2(pos, unvisited, coords):
    """Bobot MST atas U + {pos, DEPOT}; 0 pada goal (U kosong dan pos == DEPOT)."""
    if not unvisited and pos == "DEPOT":
        return 0.0
    return _mst(set(unvisited) | {pos, "DEPOT"}, coords)