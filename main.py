"""Minimum vertex cover for a batch of graphs (N <= 40).

The cover size is N minus a maximum independent set. The independent set is
found by a bitmask branch and bound: degree 0 and 1 reductions at every node,
a greedy clique-cover bound, and branching in colour order.
"""
import os


def min_cover(n, adj):
    best = 0

    def search(P, size):
        nonlocal best
        # A vertex with no neighbour left, or with one, is always safe to put
        # in the independent set (taking it never blocks more than its
        # neighbour would).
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
        # Greedy clique cover: each class is a clique of G, so an independent
        # set holds at most one vertex of each. Classes are bitmasks.
        classes = []
        U = P
        while U:
            Q = U
            cls = 0
            while Q:
                b = Q & -Q
                cls |= b
                Q &= adj[b.bit_length() - 1]
            U ^= cls
            classes.append(cls)
        k = len(classes)
        if size + k <= best:
            return
        # Branch on the vertices of the last class first: taking any of them
        # can only beat the best if size + its class number does.
        while k:
            if size + k <= best:
                return
            Q = classes[k - 1]
            k -= 1
            while Q:
                b = Q & -Q
                Q ^= b
                R = P & ~(adj[b.bit_length() - 1] | b)
                if size + 1 + R.bit_count() > best:
                    search(R, size + 1)
                P ^= b
                if size + k + (Q != 0) <= best:
                    return
    search((1 << n) - 1, 0)
    return n - best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    bit = [1 << i for i in range(64)]
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = list(map(int, f.read().split()))
        t = data[0]
        pos = 1
        out = []
        for _ in range(t):
            n = data[pos]
            end = pos + 2 + 2 * data[pos + 1]
            adj = [0] * n
            for u, v in zip(data[pos + 2:end:2], data[pos + 3:end:2]):
                adj[u] |= bit[v]
                adj[v] |= bit[u]
            pos = end
            out.append(str(min_cover(n, adj)))
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write("\n".join(out) + "\n")


main()
