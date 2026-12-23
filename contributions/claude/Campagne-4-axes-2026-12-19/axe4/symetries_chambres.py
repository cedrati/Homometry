#!/usr/bin/env python3
"""Axe 4 — invariants combinatoires plus fins que la dimension, sur la droite des rapports t = c/u (u = 1) de F1.
 (a) Points à stabilisateur non trivial : A ou B centralement symétrique (A = s - A), ou A ≅ B (paire triviale) ;
     conditions linéaires en t, énumérées sur toutes les involutions des 7 étiquettes (formes linéaires exactes).
 (b) Chambres de la droite réelle : intervalles où l'ORDRE (avec égalités) des 21+21 formes |différences| est constant.
     Les murs sont les rapports où deux formes (ou une forme et 0) coïncident en valeur absolue : ce sont R' (35 valeurs).
     On compte les chambres admissibles et on donne, pour chacune, le profil de multiplicités et le nombre d'appariements."""
import itertools, math
from fractions import Fraction as Fr
from collections import Counter
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
def pts(L, t): return [a + b*t for a, b in L]
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def admissible(t):
    A, B = pts(LA, t), pts(LB, t)
    return len(set(A)) == 7 and len(set(B)) == 7 and canon(A) != canon(B)
# (a) involutions
def involutions(n):
    def rec(rest):
        if not rest: yield []; return
        i = rest[0]
        yield from ([(i, i)] + r for r in rec(rest[1:]))
        for j in rest[1:]:
            yield from ([(i, j)] + r for r in rec([k for k in rest[1:] if k != j]))
    yield from rec(list(range(n)))
sym = {}
for nom, L in (("A", LA), ("B", LB)):
    for inv in involutions(7):
        if sum(1 for i, j in inv if i == j) != 1: continue
        # a_i + a_j = const pour toutes les paires : formes (alpha + beta t) ; égalité des sommes -> équations linéaires
        sums = [(L[i][0] + L[j][0], L[i][1] + L[j][1]) for i, j in inv]
        sols = None; ident = True
        for (a1, b1) in sums[1:]:
            a0, b0 = sums[0]
            if (a1, b1) == (a0, b0): continue
            ident = False
            if b1 == b0: sols = set(); break
            t = Fr(a0 - a1, b1 - b0); sols = {t} if sols is None else sols & {t}
        if ident: sym.setdefault(nom, set()).add("identiquement"); continue
        for t in (sols or set()):
            sym.setdefault(nom, set()).add(t)
print("(a) rapports où A est centralement symétrique :", sorted(sym.get("A", []), key=str))
print("    rapports où B est centralement symétrique :", sorted(sym.get("B", []), key=str))
for nom in ("A", "B"):
    for t in sorted(x for x in sym.get(nom, []) if x != "identiquement"):
        print(f"      t={t} ({nom}) admissible={admissible(t)}")
# (b) chambres
forms = [(L[j][0]-L[i][0], L[j][1]-L[i][1]) for L in (LA,) for i, j in itertools.combinations(range(7), 2)]
walls = set()
for (a1, b1), (a2, b2) in itertools.combinations(forms + [(0, 0)], 2):
    for s in (1, -1):
        if b1 - s*b2: walls.add(Fr(s*a2 - a1, b1 - s*b2))
W = sorted(walls)
tests = [W[0] - 1] + [(W[i] + W[i+1])/2 for i in range(len(W)-1)] + [W[-1] + 1]
def profil(t):
    A = pts(LA, t); h = Counter(abs(b - a) for a, b in itertools.combinations(A, 2))
    return dict(sorted(Counter(h.values()).items())), math.prod(math.factorial(m) for m in h.values())
def ordre(t):
    A = pts(LA, t); v = [abs(b - a) for a, b in itertools.combinations(A, 2)]
    return tuple(sorted(range(21), key=lambda i: v[i]))
ch = [(t, ordre(t), profil(t)) for t in tests if admissible(t)]
print(f"(b) murs : {len(W)} ; chambres ouvertes : {len(tests)} ; chambres admissibles : {len(ch)} ; types d'ordre distincts : {len(set(o for _, o, _ in ch))}")
for t, o, p in ch: print(f"      chambre contenant t={t} : profil {p[0]}  N={p[1]}")
print("    points des murs admissibles (rapports spéciaux) :", [str(w) for w in W if admissible(w)])
