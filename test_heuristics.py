# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Memeriksa admissibility dan consistency h1 dan h2 pada semua state instans acak kecil.

Otomatis dilewati (skip) sampai src/heuristics.py diimplementasikan.
"""
import functools
import itertools
import math
import random

import pytest

from src import heuristics


def _coords(seed, n):
    rg = random.Random(seed)
    c = {i: (rg.uniform(0, 10), rg.uniform(0, 10)) for i in range(n)}
    c["DEPOT"] = (rg.uniform(0, 10), rg.uniform(0, 10))
    return c


def _h_star(coords):
    @functools.lru_cache(None)
    def hs(pos, U):
        if not U:
            return 0.0 if pos == "DEPOT" else math.dist(coords[pos], coords["DEPOT"])
        return min(math.dist(coords[pos], coords[j]) + hs(j, U - {j}) for j in U)
    return hs


def _states(n):
    for pos in list(range(n)) + ["DEPOT"]:
        rest = [i for i in range(n) if i != pos]
        for r in range(len(rest) + 1):
            for sub in itertools.combinations(rest, r):
                yield pos, frozenset(sub)


@pytest.mark.parametrize("name", ["h1", "h2"])
@pytest.mark.parametrize("seed", range(10))
def test_admissible_dan_consistent(name, seed):
    h = getattr(heuristics, name)
    n = random.Random(seed).randint(2, 6)
    coords = _coords(seed, n)
    hs = _h_star(coords)
    try:
        for pos, U in _states(n):
            assert h(pos, U, coords) <= hs(pos, U) + 1e-9          # admissible
            succ = [(j, U - {j}) for j in U] if U else ([("DEPOT", frozenset())] if pos != "DEPOT" else [])
            for j, U2 in succ:
                c = math.dist(coords[pos], coords[j])
                assert h(pos, U, coords) <= c + h(j, U2, coords) + 1e-9  # consistent
    except NotImplementedError:
        pytest.skip(f"{name} belum diimplementasikan")
