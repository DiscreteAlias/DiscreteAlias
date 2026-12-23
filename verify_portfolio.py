"""Run with python3 verify_portfolio.py (Python 3.10+, standard library).

Check the finite examples in CHECKS.md, 22 Dec 2026.
This checks three board sizes, two specific boards, and the finite spin
configuration. It establishes neither the universal period nor an energy bound.

Public definitions
https://github.com/DiscreteAlias/matching-boundary/tree/main/linear
https://github.com/DiscreteAlias/kagome-plateau/blob/main/paper/kagome-79.tex
"""
from collections import Counter, deque
from functools import cache
from itertools import product
from math import comb


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label} expected {expected}, observed {actual}")
    print(f"PASS  {label}  {actual}")


def rook_counts():
    # A square is an edge joining a row to a column. At cap two the connected
    # components with edges are paths or even cycles of length at least four.
    # A consists only of cycles. B has at least one path. Ignore empty lines.
    # Count nonadjacent edge choices on a path by removing the mandatory gaps.
    def path(n, j):
        return comb(n + 1 - j, j) if 0 <= 2*j <= n + 1 else 0

    # For a cycle, condition on one edge being absent or present.
    def cycle(n, j):
        return path(n - 1, j) + path(n - 3, j - 1)

    # Store every possible vector of counts for 0 through 9 rooks. Multiplying
    # a vector by a component's polynomial adds that component to the board.
    seen = [[set(), set()] for _ in range(31)]
    seen[0][0].add((1,) + (0,)*9)
    for size in range(1, 31):
        for is_path, count in [(True, path), (False, cycle)]:
            if not is_path and (size < 4 or size % 2):
                continue
            part = [count(size, j) for j in range(10)]
            for n in range(size, 31):
                for prior in (0, 1):
                    for p in seen[n - size][prior]:
                        seen[n][prior or is_path].add(tuple(
                            sum(p[k-j] * part[j] for j in range(k+1))
                            for k in range(10)))
    for n, high, low in [(26, 46400, 46618), (28, 164416, 163592), (30, 468704, 488852)]:
        a, b = seen[n]
        got = max(p[9] for p in a), min(p[9] for p in b)
        check(got, (high, low), f"{n} squares, max A and min B")

    # A second method works directly on the example rows and columns.
    a = [(i-i%2, i-i%2+1) for i in range(14)]
    b = [(0,), (0,)] + [(s+i, s+(i+1)%m) for s, m in [(1, 5), (6, 8)] for i in range(m)]
    for name, rows, expected in [('A', a, 164416), ('B', b, 163592)]:
        @cache
        def ways(i, used):
            need = 9 - used.bit_count()
            if need == 0:
                return 1
            if len(rows) - i < need:
                return 0
            return ways(i+1, used) + sum(ways(i+1, used | (1 << j))
                                        for j in rows[i] if not used & (1 << j))
        check(ways(0, 0), expected, f"example board {name} by row assignments")
        ways.cache_clear()


def magnet(m):
    # Centers form a periodic triangular lattice. Each spin is an edge.
    side = 69
    centers = list(product(range(side), repeat=2))
    steps = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]

    def neighbors(v):
        return [((v[0]+x) % side, (v[1]+y) % side) for x, y in steps]

    def color(v):
        return (v[0] - v[1]) % 3

    def east(v):
        return ((v[0]+1) % side, v[1])

    def a(i):
        return (-i % side, -i % side)

    edges = {(v, east(v)) for v in centers if color(v) == 0}
    for i in range(1, m):
        edges.remove((a(i), east(a(i))))
    edges.update((a(i), east(a(i+1))) for i in range(m))
    # A selected horizontal edge is anchored at its west end. Each inserted
    # edge points down and is anchored at its lower end in the up triangle.
    incidence = Counter(v for edge in edges for v in edge)
    failures = [{v for v in centers if color(v) == c and incidence[v] != 1}
                for c in range(3)]
    for u, v in edges:
        if v not in neighbors(u):
            raise ValueError("non-neighbor edge")
        anchor = u if east(u) == v else v
        for c in {0, 1, 2} - {color(u), color(v)}:
            failures[c].add(anchor)

    # A window of radius four passes for c iff the nearest failure is farther
    # than four steps from its center. Use a multi-source distance calculation.
    def distances(bad):
        dist = dict.fromkeys(bad, 0)
        queue = deque(bad)
        while queue:
            u = queue.popleft()
            for v in neighbors(u):
                if v not in dist:
                    dist[v] = dist[u] + 1
                    queue.append(v)
        return dist

    ds = [distances(bad) for bad in failures]
    allowed = Counter(tuple(c for c in range(3) if ds[c][v] > 4) for v in centers)
    chosen = {v: max(range(3), key=lambda c: ds[c][v]) for v in centers}
    changes = sum(any(chosen[w] != chosen[v] for w in neighbors(v)) for v in centers)
    return len(edges), ds[0][east(a(m))], dict(allowed), changes


if __name__ == "__main__":
    rook_counts()
    flips, separation, colors, changes = magnet(17)
    check((flips, separation), (1588, 33), "flipped spins and endpoint distance")
    check(colors, {(0,): 61, (1,): 61, (0, 1): 4639}, "windows by passing colors")
    check(changes, 346, "centers with a differently colored neighbor")
    # Negative control outside the construction's size hypothesis.
    short = magnet(4)
    check(short[:2], (1588, 7), "short string keeps the extra flip, distance seven")
    check(short[2].get((), 0), 10, "failing windows after shortening the string")
