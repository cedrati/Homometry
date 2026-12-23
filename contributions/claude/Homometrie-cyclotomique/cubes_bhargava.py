#!/usr/bin/env python3
"""[Calc] Cubes de Bhargava (2×2×2 entiers) : la fibre de l'hyperdéterminant au-dessus d'un discriminant D
se décompose en orbites indexées par le groupe de classes (Claude, 17/12/2026).

Pour chaque cube A ∈ [−r, r]^8, on calcule les trois formes quadratiques binaires Q_i(x, y) = −det(M_i x − N_i y)
(conventions de Bhargava, Higher composition laws I), et l'on vérifie :
  (1) disc(Q1) = disc(Q2) = disc(Q3) = D (hyperdéterminant de Cayley) ;
  (2) LOI DU CUBE : Q1·Q2·Q3 = classe neutre dans Cl(D) (pour des formes primitives) ;
  (3) l'ensemble des paires de classes (Q1, Q2) obtenues pour D, comparé à h(D)², qui est le nombre attendu
      d'orbites de cubes projectifs de discriminant D (Bhargava : orbites ↔ couples de classes).
On ne garde que D < 0 et les cubes dont les trois formes sont primitives et définies positives.
usage : python3 cubes_bhargava.py r"""
import itertools, sys, math
from collections import defaultdict
import cypari2
pari = cypari2.Pari()
r = int(sys.argv[1])
def det2(m): return m[0][0]*m[1][1] - m[0][1]*m[1][0]
def form(M, N):
    # −det(M x − N y) = −det M x² + (m00 n11 + m11 n00 − m01 n10 − m10 n01) x y − det N y²
    return (-det2(M), M[0][0]*N[1][1] + M[1][1]*N[0][0] - M[0][1]*N[1][0] - M[1][0]*N[0][1], -det2(N))
stats = defaultdict(int); pairs = defaultdict(set); law_fail = 0; law_ok = 0
for cube in itertools.product(range(-r, r+1), repeat=8):
    a, b, c, d, e, f, g, h = cube    # a=a000 b=a100 c=a010 d=a001 e=a110 f=a101 g=a011 h=a111
    Q1 = form([[a, c], [d, g]], [[b, e], [f, h]])
    Q2 = form([[a, d], [b, f]], [[c, g], [e, h]])
    Q3 = form([[a, b], [c, e]], [[d, f], [g, h]])
    D = [q[1]**2 - 4*q[0]*q[2] for q in (Q1, Q2, Q3)]
    if not (D[0] == D[1] == D[2]): stats['disc différents'] += 1; continue
    D = D[0]
    if D >= 0 or any(q[0] <= 0 for q in (Q1, Q2, Q3)): continue
    if any(math.gcd(math.gcd(q[0], q[1]), q[2]) != 1 for q in (Q1, Q2, Q3)): continue
    F = [pari.qfbred(pari.Qfb(*q)) for q in (Q1, Q2, Q3)]
    prod = pari.qfbred(F[0] * F[1] * F[2])
    one = pari.qfbred(pari(f"qfbprimeform({D},1)"))
    if prod == one: law_ok += 1
    else: law_fail += 1
    pairs[D].add((str(F[0]), str(F[1])))
print(f"r={r} : cubes primitifs définis positifs testés = {law_ok + law_fail} ; loi Q1·Q2·Q3 = 1 : vérifiée {law_ok}, échecs {law_fail} ; discriminants inégaux : {stats['disc différents']}")
print("  D : paires de classes (Q1,Q2) atteintes / h(D)² attendu")
for D in sorted(pairs, reverse=True)[:25]:
    hD = int(pari.qfbclassno(D))
    print(f"   D={D:5d} h={hD} : {len(pairs[D])} / {hD*hD}")
