# Catatan: berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""A*, Greedy Best-First, dan UCS pada ruang keadaan rute kurir.

Konvensi hitung (sama dengan Bagian 6.3 dokumen M2):
  - state = (posisi, frozenset belum_dikunjungi); graph search dengan explored set.
  - expanded: state yang diambil dari frontier dan diperluas (state goal tidak dihitung).
  - tie-breaking: urutan masuk frontier (FIFO); penerus dibangkitkan menurut indeks menaik.
  - f(n): A* = g + h ; UCS = g ; Greedy = h.
"""
import heapq
import itertools
import time
from dataclasses import dataclass, field
from math import dist


@dataclass
class SearchResult:
    route: list = field(default_factory=list)  # urutan: DEPOT, ..., DEPOT
    cost: float = 0.0                          # total jarak (km)
    expanded: int = 0
    generated: int = 0
    time_ms: float = 0.0


def _cari(scenario, mode, heuristic=None):
    """Mesin pencarian tunggal. mode: "ucs", "astar", atau "greedy"."""
    t0 = time.perf_counter()
    c = scenario.coords
    mulai = ("DEPOT", frozenset(range(scenario.n)))
    urutan = itertools.count()  # penghitung untuk tie-breaking FIFO

    def nilai_f(g, state):
        h = heuristic(state[0], state[1], c) if heuristic else 0.0
        if mode == "ucs":
            return g
        if mode == "astar":
            return g + h
        return h  # greedy

    # elemen frontier: (f, urutan_masuk, g, state, state_induk)
    frontier = [(nilai_f(0.0, mulai), next(urutan), 0.0, mulai, None)]
    explored = {}  # state -> state induk (dipakai untuk menyusun rute)
    expanded = 0
    generated = 1

    while frontier:
        _, _, g, state, induk = heapq.heappop(frontier)
        if state in explored:
            continue
        explored[state] = induk
        posisi, sisa = state

        # goal: semua alamat sudah dikunjungi dan kurir kembali di depot
        if not sisa and posisi == "DEPOT":
            rute = []
            saat_ini = state
            while saat_ini is not None:
                rute.append(saat_ini[0])
                saat_ini = explored[saat_ini]
            rute.reverse()
            ms = (time.perf_counter() - t0) * 1000
            return SearchResult(rute, g, expanded, generated, ms)

        expanded += 1
        if sisa:
            penerus = [((j, sisa - {j}), dist(c[posisi], c[j])) for j in sorted(sisa)]
        else:
            penerus = [(("DEPOT", frozenset()), dist(c[posisi], c["DEPOT"]))]

        for state_baru, biaya in penerus:
            if state_baru in explored:
                continue
            generated += 1
            g_baru = g + biaya
            heapq.heappush(frontier, (nilai_f(g_baru, state_baru), next(urutan), g_baru, state_baru, state))
    return None


def astar(scenario, heuristic):
    return _cari(scenario, "astar", heuristic)


def greedy_best_first(scenario, heuristic):
    return _cari(scenario, "greedy", heuristic)


def ucs(scenario):
    return _cari(scenario, "ucs")