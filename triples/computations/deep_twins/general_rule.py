"""The general rule: cut a stack into pieces with the same imbalance, and put them in the opposite order (note 27).

python3 general_rule.py                      the two counterexamples to the first conjecture
python3 general_rule.py levels               one use is not always enough (a few minutes)
python3 general_rule.py families.txt [k n]   checks every family found by all_stacks.c (part k of n; slow)
"""
import random
import sys
from collections import defaultdict

from deep_twins import build, readings

P = (1 << 61) - 1
rng = random.Random(5)


def setting():
    t, z = rng.randrange(2, P), rng.randrange(2, P)
    i = pow(1 + t * t, -1, P)
    return (1 - t * t) * i % P, 2 * t * i % P, z, pow(z, -1, P)


SETTINGS = [setting() for _ in range(4)]


def matrix(a, q):
    """Matrix of the faces at the distances a: E Z^a1 E Z^a2 ... E, modulo P."""
    c, s, z, y = q
    m = (c, s, s, -c)
    for g in a:
        u, v = pow(y, g, P), pow(z, g, P)
        p, q, r, t = m[0] * u, m[1] * v, m[2] * u, m[3] * v
        m = ((p * c + q * s) % P, (p * s - q * c) % P, (r * c + t * s) % P, (r * s - t * c) % P)
    return m


def light(a):
    return tuple(matrix(a, q)[0] for q in SETTINGS)


def same_imbalance(a, b):
    """X12 / X21 is the same for both pieces."""
    return all((x[1] * y[2] - x[2] * y[1]) % P == 0 for x, y in ((matrix(a, q), matrix(b, q)) for q in SETTINGS))


def flat(a):
    return min(a, a[::-1])


def block_rule(a):
    """All stacks obtained by repeating the first rule: one block, opposite distances."""
    seen, todo = {flat(a)}, [flat(a)]
    while todo:
        x = todo.pop()
        for s in (x, x[::-1]):
            for block, gaps in readings(s):
                t = flat(build(block, gaps[::-1]))
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
    return seen


def general_rule(a):
    """All stacks obtained by ONE cut into pieces with the same imbalance, in the opposite order."""
    out = {flat(a)}
    for s in (a, a[::-1]):
        faces = [0]
        for g in s:
            faces.append(faces[-1] + g)
        end = faces[-1]

        def piece(i, j):
            q = [i] + [p for p in faces if i < p < j] + [j]
            return tuple(y - x for x, y in zip(q, q[1:]))

        for j in range(1, end):
            first, memo = piece(0, j), {}
            if len(first) == 1:
                continue

            def rest(i):                    # a piece can end where there is no face: the distance is then 0
                if i not in memo:
                    k = min(p for p in faces if p > i) if i in faces else i
                    memo[i] = []
                    for e in range(k + 1, end + 1):
                        y = piece(k, e)
                        if same_imbalance(first, y):
                            memo[i] += [[(k - i, y)]] if e == end else [[(k - i, y)] + z for z in rest(e)]
                return memo[i]

            for z in rest(j):
                pieces, gaps = [first] + [y for _, y in z], [g for g, _ in z]
                t = pieces[-1]
                for g, y in zip(gaps[::-1], pieces[-2::-1]):
                    t = t + (g,) + y if g else t[:-1] + (t[-1] + y[0],) + y[1:]
                out.add(flat(t))
    return out


if __name__ == "__main__":
    if len(sys.argv) == 1:
        block, gaps = (1, 1, 2), (0, 1)
        one = build(build(block, gaps), gaps)
        two = build(build(block, gaps[::-1]), gaps)
        print("Three levels, %d layers: same light %s" % (sum(one), light(one) == light(two)))
        print("  ", one, "\n  ", two)
        a, b = (1, 2, 3, 2, 2, 3, 3, 1, 4, 3, 2), (1, 3, 2, 2, 3, 2, 3, 3, 4, 1, 2)
        print("Two blocks, %d layers: same light %s; found by repeating the block rule %s; found by the general rule %s"
              % (sum(a), light(a) == light(b), flat(b) in block_rule(a), flat(b) in general_rule(a)))
        x, v = (1, 2, 3, 1), (2, 1, 4, 3, 2)
        print("The blocks", x, "and", v, "have the same imbalance:", same_imbalance(x, v))
    elif sys.argv[1] == "levels":
        block, gaps = (1, 1, 2), (0, 1)
        f = [build(build(block, p), q) for p in (gaps, gaps[::-1]) for q in (gaps, gaps[::-1])]
        print("The family of 40 layers. 1 = joined by one use of the general rule:")
        for x in f:
            found = general_rule(x)
            print("  ", [int(flat(y) in found) for y in f])
    else:
        families = defaultdict(set)
        for line in open(sys.argv[1]):
            n, h, m = map(int, line.split())
            faces = [i for i in range(n + 1) if m >> i & 1]
            families[n, h].add(flat(tuple(y - x for x, y in zip(faces, faces[1:]))))
        k, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
        part = sorted(families.items())[k::n]
        wrong = blocks = 0
        for key, family in part:
            a = min(family)
            assert len({light(x) for x in family}) == 1
            blocks += block_rule(a) != family
            if general_rule(a) != family:
                wrong += 1
                print("NOT EXPLAINED", key, family)
        print("families %d, not explained by blocks %d, not explained by the general rule %d" % (len(part), blocks, wrong))
