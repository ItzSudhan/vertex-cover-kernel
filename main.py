"""Minimum vertex cover for a batch of graphs (N <= 40).

The cover size is N minus a maximum independent set. At the root, vertices of
degree 0 and 1 are peeled off, the graph is split into connected parts, and
cliques and cycles are answered directly. Each remaining part is searched by a
bitmask branch and bound: a greedy clique cover bounds each branch, the search
branches in colour order, and a greedy independent set seeds the best size.
Vertices are walked from the highest bit down, here and in the root peeling,
part split and renumbering (bit_length and table lookups, no Q & -Q
temporaries), and sparse parts are renumbered by descending degree so the
cover still starts from the least connected vertices.
"""
import os


def search(P, size, best, A, B):
    """Best independent set size found so far, searching the vertices P.

    A[i] and B[i] are the neighbours and the bit of the vertex whose
    bit_length is i.
    """
    # Greedy clique cover: each class is a clique of G, so an independent set
    # holds at most one vertex of each. The first best - size classes are only
    # counted; the vertices beyond them are kept in classes to branch on.
    U = P
    c = cut = best - size if best > size else 0
    while c:
        if not U:
            return best
        Q = U
        while Q:
            i = Q.bit_length()
            U ^= B[i]
            Q &= A[i]
        c -= 1
    if not U:
        return best
    classes = []
    while U:
        Q = U
        cls = 0
        while Q:
            i = Q.bit_length()
            cls |= B[i]
            Q &= A[i]
        U ^= cls
        classes.append(cls)
    k = len(classes) + cut
    # Branch on the vertices of the last class first: taking one of them can
    # only beat the best if size + its class number does.
    s1 = size + 1
    for Q in reversed(classes):
        k -= 1
        while Q:
            i = Q.bit_length()
            b = B[i]
            Q ^= b
            R = P & ~A[i] ^ b
            if R:
                best = search(R, s1, best, A, B)
            elif s1 > best:
                best = s1
            P ^= b
            if size + k + (Q != 0) <= best:
                return best
        if size + k <= best:
            return best
    return best


def seed(P, A, B):
    """Size of an independent set taken greedily from the highest vertex."""
    s = 0
    while P:
        i = P.bit_length()
        P &= ~A[i] ^ B[i]
        s += 1
    return s


BB = [0] + [1 << i for i in range(64)]


def min_cover(n, adj):
    degs = [a.bit_count() for a in adj]
    s = sum(degs)
    lo = min(degs)
    if s == n * (n - 1):
        return n - 1
    P = (1 << n) - 1
    if lo >= 2 and (2 * lo >= n - 1 or s > 8 * n) and max(degs) > 2:
        # Nothing to peel, and connected (or dense enough to search whole).
        A = [0] + adj
        return n - search(P, 0, seed(P, A, BB), A, BB)
    size = 0
    if lo <= 1:
        # A vertex with no neighbour left, or with one, is always safe to put
        # in the independent set.
        changed = True
        while changed:
            changed = False
            Q = P
            while Q:
                i = Q.bit_length()
                b = BB[i]
                Q ^= b
                nb = adj[i - 1] & P
                if not nb:
                    size += 1
                    P ^= b
                elif not nb & (nb - 1):
                    size += 1
                    P &= ~(b | nb)
                    Q &= ~nb
                    changed = True
    while P:
        # One connected part at a time.
        C = F = BB[P.bit_length()]
        while F:
            i = F.bit_length()
            F ^= BB[i]
            nb = adj[i - 1] & P & ~C
            C |= nb
            F |= nb
        P &= ~C
        verts = []
        Q = C
        while Q:
            i = Q.bit_length()
            Q ^= BB[i]
            verts.append(i - 1)
        verts.reverse()
        k = len(verts)
        cd = [(adj[v] & C).bit_count() for v in verts]
        e2 = sum(cd)
        if e2 == k * (k - 1):
            size += 1
            continue
        if e2 == 2 * k and max(cd) == 2:
            size += k // 2
            continue
        if e2 <= 8 * k and min(cd) != max(cd):
            # Sparse part: renumber by descending degree, so that the walk
            # from the highest bit starts the cover from the least connected
            # vertices.
            order = sorted(range(k), key=cd.__getitem__, reverse=True)
            pos = [0] * (n + 1)
            for i, j in enumerate(order):
                pos[verts[j] + 1] = BB[i + 1]
            nadj = []
            for j in order:
                a = adj[verts[j]] & C
                m = 0
                while a:
                    i = a.bit_length()
                    a ^= BB[i]
                    m |= pos[i]
                nadj.append(m)
            A = [0] + nadj
            size += search((1 << k) - 1, 0, seed((1 << k) - 1, A, BB), A, BB)
        else:
            A = [0] + adj
            size += search(C, 0, seed(C, A, BB), A, BB)
    return n - size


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
