# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Utilitas pengujian: biaya optimal eksak (Held-Karp) untuk memverifikasi data dan heuristik."""
import math


def optimal_cost(depot, pts):
    n = len(pts)
    if n == 0:
        return 0.0
    d0 = [math.dist(depot, p) for p in pts]
    D = [[math.dist(a, b) for b in pts] for a in pts]
    INF = float("inf")
    dp = [[INF] * n for _ in range(1 << n)]
    for i in range(n):
        dp[1 << i][i] = d0[i]
    for m in range(1, 1 << n):
        for i in range(n):
            if dp[m][i] == INF:
                continue
            for j in range(n):
                if m >> j & 1:
                    continue
                v = dp[m][i] + D[i][j]
                if v < dp[m | 1 << j][j]:
                    dp[m | 1 << j][j] = v
    return min(dp[(1 << n) - 1][i] + d0[i] for i in range(n))
