"""Minimum vertex cover for a batch of graphs (N <= 40).

The cover size is N minus a maximum independent set. The independent set is
found by a bitmask branch and bound: low-degree reductions at every node, a
greedy clique-cover bound, and branching in colour order.
"""
import os
import sys


def min_cover(n, adj):
    full = (1 << n) - 1
    best = 0

    def search(P, size):
        nonlocal best
        # reductions: vertices of degree 0 or 1, and degree 2 inside a triangle
        changed = True
        while changed:
            changed = False
            Q = P
            while Q:
                b = Q & -Q
                Q ^= b
                nb = adj[b.bit_length() - 1] & P
                if not nb:
                    size += 1
                    P ^= b
                elif not nb & (nb - 1):
                    size += 1
                    P &= ~(b | nb)
                    Q &= ~nb
                    changed = True
        if not P:
            if size > best:
                best = size
            return
        # greedy clique cover: each class is a clique of G, so it holds at
        # most one vertex of any independent set
        order = []
        cols = []
        U = P
        c = 0
        while U:
            c += 1
            Q = U
            while Q:
                b = Q & -Q
                v = b.bit_length() - 1
                U ^= b
                order.append(v)
                cols.append(c)
                Q &= adj[v]
        i = len(order) - 1
        while i >= 0:
            if size + cols[i] <= best:
                return
            v = order[i]
            search(P & ~(adj[v] | (1 << v)), size + 1)
            P &= ~(1 << v)
            i -= 1

    search(full, 0)
    return n - best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read().split()
        t = int(data[0])
        pos = 1
        out = []
        for _ in range(t):
            n = int(data[pos])
            m = int(data[pos + 1])
            pos += 2
            adj = [0] * n
            for k in range(m):
                u = int(data[pos])
                v = int(data[pos + 1])
                pos += 2
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            out.append(str(min_cover(n, adj)))
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write("\n".join(out) + "\n")


main()
