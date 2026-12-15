#!/usr/bin/env python3
"""Exact minimum spanning tree solver.

Reads one graph from the only file in the input directory
(MAKEFUN_INPUT_DIR, default /input) and writes the MST total weight,
or -1 when disconnected, to the matching .out file in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).

Input: "n m" then m lines "u v w" (0-based, 0 <= w < 2^62).
Method: Kruskal with union-find (path halving, union by size). Each
edge is packed into one int, (w << 32) | (u << 16) | v -- vertex ids
fit in 16 bits because n <= 50,000 -- so sorting plain ints orders
edges by weight.
"""
import os


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = []
    append = edges.append
    pos = 2
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        if u != v:
            append((w << 32) | (u << 16) | v)
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    used = 0
    need = n - 1
    for e in edges:
        ru = (e >> 16) & 65535
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = e & 65535
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            used += 1
            if used == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out), "w", encoding="utf-8") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
