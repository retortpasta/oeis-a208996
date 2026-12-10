"""Exact Ehrhart certificate for A208996. Python 3, standard library."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F


def vertices(m):
    """Independent tight rows give a forest on m beads and a ground node."""
    for chosen in combinations(range(2*m), m-1):
        for signs in product([-1, 1], repeat=m-1):
            adj = [[] for _ in range(m+1)]
            for i, s in zip(chosen, signs):
                j = m if i < m else (i+1) % m
                i %= m
                adj[j].append((i, s))
                adj[i].append((j, -s))
            vals = {}

            def dfs(i, v, component):
                if i in vals:
                    return v == vals[i]
                vals[i] = v
                component.add(i)
                return all(dfs(j, v+s, component) for j, s in adj[i])

            if not dfs(m, 0, set()):
                continue
            free = set()
            start = next(i for i in range(m) if i not in vals)
            if not dfs(start, 0, free) or len(vals) < m+1:
                continue
            shift = F(-sum(vals.values()), len(free))
            v = tuple(vals[i] + shift*(i in free) for i in range(m))
            if all(abs(x) <= 1 and abs(x-v[i-1]) <= 1 for i, x in enumerate(v)):
                yield v


def count(n):
    total = 0
    for a in range(-n, n+1):
        for b in range(max(-n, a-n), min(n, a+n)+1):
            for c in range(max(-n, b-n), min(n, b+n)+1):
                s = a+b+c
                lo = max(-n, c-n, -s-n, -s-a-n, -((s+n)//2))
                hi = min(n, c+n, -s+n, -s-a+n, (n-s)//2)
                total += max(0, hi-lo+1)
    assert (total+4) % 5 == 0
    return (total+4)//5


def multiply(a, b):
    p = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            p[i+j] += u*v
    return p


def main():
    v = set(vertices(5))
    hist = Counter(max(x.denominator for x in w) for w in v)
    assert hist == {1: 10, 2: 10, 5: 10}
    assert all((10*x).denominator == 1 for w in v for x in w)
    den = [1]
    for factor in [[1, -1]]*5 + [[1, 1]]*2 + [[1]*5]:
        den = multiply(den, factor)
    num = [0, 3, 11, 22, 36, 39, 32, 25, 14, 0, -1, 1]
    full = [u+v for u, v in zip(num, den)]
    assert full[-1] == 0
    assert sum(full) and sum((-1)**i*x for i, x in enumerate(full))
    assert len({sum(full[i::5]) for i in range(5)}) > 1
    values = [count(n) for n in range(50)]
    assert multiply(den, values)[:50] == full+[0]*(50-len(full))
    print("A208996: vertex denominators", dict(hist))
    print("a(0)..a(49):", *values)


if __name__ == '__main__':
    main()
