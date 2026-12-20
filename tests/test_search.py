# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Uji penerimaan M3: perilaku A*, UCS, dan Greedy pada skenario S1-S7.

Pengujian ini otomatis dilewati (skip) sampai fungsi pada src/search.py
dan src/heuristics.py diimplementasikan.
"""
import math

import pytest

from src import heuristics, search
from src.data_loader import load_all

SKENARIO = load_all("data")
IDS = [s.id for s in SKENARIO]


def _jalankan(fn, *args):
    try:
        return fn(*args)
    except NotImplementedError:
        pytest.skip("belum diimplementasikan")


def _valid(s, route):
    return (route[0] == "DEPOT" and route[-1] == "DEPOT"
            and sorted(route[1:-1]) == list(range(s.n)))


def _biaya(s, route):
    return sum(math.dist(s.coords[a], s.coords[b]) for a, b in zip(route, route[1:]))


METODE_OPTIMAL = {
    "ucs": lambda s: search.ucs(s),
    "astar_h1": lambda s: search.astar(s, heuristics.h1),
    "astar_h2": lambda s: search.astar(s, heuristics.h2),
}


@pytest.mark.parametrize("nama", METODE_OPTIMAL)
@pytest.mark.parametrize("s", SKENARIO, ids=IDS)
def test_metode_optimal_menghasilkan_biaya_optimal(nama, s):
    r = _jalankan(METODE_OPTIMAL[nama], s)
    assert _valid(s, r.route)
    assert r.cost == pytest.approx(_biaya(s, r.route), abs=1e-6)   # biaya = jumlah jarak rute
    assert r.cost == pytest.approx(s.acuan_optimal, abs=1e-3)      # sama dengan acuan optimal


@pytest.mark.parametrize("s", SKENARIO, ids=IDS)
def test_greedy_valid_dan_tidak_lebih_baik_dari_optimal(s):
    r = _jalankan(lambda x: search.greedy_best_first(x, heuristics.h1), s)
    assert _valid(s, r.route)
    assert r.cost == pytest.approx(_biaya(s, r.route), abs=1e-6)
    assert r.cost >= s.acuan_optimal - 1e-3


@pytest.mark.parametrize("s", SKENARIO, ids=IDS)
def test_heuristik_mengurangi_ekspansi_pada_s1_s7(s):
    """Hipotesis M2 (Bagian 7.3), berlaku pada S1-S7: A*(h2) <= A*(h1) <= UCS (jumlah expanded)."""
    ucs = _jalankan(METODE_OPTIMAL["ucs"], s)
    a1 = _jalankan(METODE_OPTIMAL["astar_h1"], s)
    a2 = _jalankan(METODE_OPTIMAL["astar_h2"], s)
    assert a1.expanded <= ucs.expanded
    assert a2.expanded <= a1.expanded


def test_ucs_menelusuri_seluruh_ruang_state_pada_s5():
    s = next(x for x in SKENARIO if x.id == "S5")
    r = _jalankan(METODE_OPTIMAL["ucs"], s)
    assert r.expanded <= s.n * 2 ** (s.n - 1) + 2   # batas atas jumlah state (Bagian 3.2 M2)
