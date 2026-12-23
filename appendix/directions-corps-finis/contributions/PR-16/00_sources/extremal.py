# Point precis 1 : sur le domaine exhaustif deja utilise, (a) r <= ell' + 1 et valeurs de tau ; (b) cas d'egalite :
# Q vide ? etoile de Johnson (coeur n-1, petales epingles) ? croisements actif-actif tous sur V aux instants du coeur ?
# (c) n = 2, r >= 3 : tous les actifs concurrents en un point de V ? (d) n = 1, r >= 2 : egalite impossible ?
import itertools
from collections import Counter
from epinglage import *
c = Counter(); ex = {}
for p, kmax, Vs in ((5, 4, None), (7, 4, "V0"), (7, 3, None)):
    P = [(w, a) for w in range(1, p) for a in range(p)]
    VV = [{0}] if Vs == "V0" else ([{0}, {0, 1}] + [{0, 1, x} for x in range(2, p)])
    for V in VV:
        n = len(V)
        for k in range(1, kmax + 1):
            for oth in itertools.combinations([q for q in P if q != (1, 0)], k - 1):
                M = [(1, 0)] + list(oth); T = T_of(V, M, p)
                if not T or len(T) > p - 2: continue
                for X in P:
                    if X in M or not free(V, M, X, p): continue
                    A = minimal_support(V, M, X, p); r = len(A)
                    if r == 0: continue
                    pins, P1, Q, A1, A2, edges, tau, D, ev = pin_structure(V, A, p)
                    Tp = set(ev); ell = len(Tp) - n
                    c["cas"] += 1; c[("tau", tau)] += 1
                    if r > ell + 1: c["VIOLATION r > ell+1"] += 1; ex.setdefault("violation", (p, V, A, X))
                    if r == ell + 1 and r >= 2:
                        c[("egalite", n, r, "Q vide" if not Q else "Q non vide")] += 1
                        K = set.intersection(*D.values())
                        star = len(K) == n - 1 and len({frozenset(D[i] - K) for i in D}) == r and all(len(D[i] - K) == 1 for i in D)
                        petals_pinned = all(pins.get(next(iter(D[i] - K)), set()) == {i} for i in D) if star else False
                        cross_ok = all(t in K for t, prs in ev.items() for pr in prs if all(x[0] == "Y" for x in pr))
                        c[("egalite: etoile+petales epingles+croisements au coeur", star and petals_pinned and cross_ok)] += 1
                        if n == 2 and r >= 3:
                            conc = any(len({(A[i][1] + A[i][0] * t) % p for i in range(r)}) == 1 and ((A[0][1] + A[0][0] * t) % p) in V for t in range(p))
                            c[("n=2, r>=3 egalite : faisceau concurrent sur V", conc)] += 1
                            ex.setdefault(("n2", r), (p, sorted(V), A, X))
                        if n == 1: ex.setdefault(("n1 egalite", r), (p, sorted(V), A, X))
for k, v in sorted(c.items(), key=str): print(k, v)
for k, v in ex.items(): print("exemple", k, v)
