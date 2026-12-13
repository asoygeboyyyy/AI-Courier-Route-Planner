# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""A*, Greedy Best-First, dan UCS pada ruang keadaan rute kurir. (Milestone 3.)

Konvensi hitung (harus sama dengan Bagian 6.3 dokumen M2):
  - state = (posisi, frozenset belum_dikunjungi); graph search dengan explored set.
  - expanded: state yang diambil dari frontier dan diperluas (state goal tidak dihitung).
  - tie-breaking: urutan masuk frontier (FIFO); penerus dibangkitkan menurut indeks menaik.
  - f(n): A* = g + h ; UCS = g ; Greedy = h.
"""

from dataclasses import dataclass, field


@dataclass
class SearchResult:
    route: list = field(default_factory=list)  # urutan: DEPOT, ..., DEPOT
    cost: float = 0.0                          # total jarak (km)
    expanded: int = 0
    generated: int = 0
    time_ms: float = 0.0


def astar(scenario, heuristic):
    raise NotImplementedError("TODO M3")


def greedy_best_first(scenario, heuristic):
    raise NotImplementedError("TODO M3")


def ucs(scenario):
    raise NotImplementedError("TODO M3")
