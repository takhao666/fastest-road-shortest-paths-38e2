#!/usr/bin/env python3
"""Fastest multi-source Dijkstra over up to 32 weighted directed maps.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory) and writes one "reachable sum" line per map to
/output/<id>.out (MAKEFUN_OUTPUT_DIR overrides).

Speed notes: one bulk int parse of the whole file, adjacency as lists of
(v, w) tuples, a binary heap with lazy deletion, self-loops dropped at
build time, and every hot-loop name bound to a local.
"""
import os
from heapq import heapify, heappop, heappush

INF = 1 << 62


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    # map(int, ...) over split bytes is the fastest stdlib bulk parse here
    nums = list(map(int, data.split()))
    pos = 1
    out = []
    append = out.append
    for _ in range(nums[0]):
        n = nums[pos]; m = nums[pos + 1]; s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            u = nums[pos]; v = nums[pos + 1]
            if u != v:
                adj[u].append((v, nums[pos + 2]))
            pos += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:  # skip duplicate hubs, they add no shorter path
                dist[h] = 0
                heap.append((0, h))
        heapify(heap)
        pop = heappop; push = heappush
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        # reachable count and distance sum in one pass over final distances
        cnt = 0; total = 0
        for d in dist:
            if d != INF:
                cnt += 1; total += d
        append(f"{cnt} {total}")
    os.makedirs(out_dir, exist_ok=True)
    payload = "\n".join(out) + "\n"
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(payload)


if __name__ == "__main__":
    solve()
