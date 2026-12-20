#!/usr/bin/env python3
"""Fastest multi-source Dijkstra over up to 32 weighted directed maps.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory) and writes one "reachable sum" line per map to
/output/<id>.out (MAKEFUN_OUTPUT_DIR overrides).
"""
import heapq
import os


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            adj[u].append((v, w))
        dist = [None] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append((0, h))
        heapq.heapify(heap)
        while heap:
            d, u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv is None or nd < dv:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        reach = [d for d in dist if d is not None]
        out.append(f"{len(reach)} {sum(reach)}")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
