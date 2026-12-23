#!/usr/bin/env python3
"""Recherche de contre-exemples hors du cadre k = 7 : paires homométriques non triviales de k points (k = 4, 5, 6, 8),
énumérées exhaustivement jusqu'à un diamètre donné. Partie purement linéaire (aucun moteur factoriel) :
  Φ = [N_A^T | -N_B^T] (|L| x 2k), c = dim ker Φ^T, K_σ = ker M_σ.
Relations testées :
  (I)  dim ker Φ - c = 2k - |L|                         [D] (rang-noyau) — contrôle
  (R)  max_σ dim K_σ = dim ker Φ, atteint par un SEUL sous-espace, égal à ker Φ   [candidate]
  (R') Σ_σ K_σ = ker Φ                                   [candidate]
Plafond : paires avec plus de PLAFOND appariements ignorées et comptées (aucune conclusion sur elles)."""
import itertools, json, sys, math
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
PLAFOND = 20000
def rref(rows, n):
    M = [[Fr(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv
def ker(rows, n):
    R, piv = rref(rows, n); B = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        B.append(v)
    return B
def canon(rows, n): return tuple(map(tuple, rref(rows, n)[0]))
def etudier(A, B):
    k = len(A); n = 2*k
    dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2): dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    cles = sorted(dA); L = cles; col = {l: x for x, l in enumerate(L)}
    nb = math.prod(math.factorial(len(dA[d])) for d in cles)
    if nb > PLAFOND: return dict(A=A, B=B, ignore=True, nb_appariements=nb)
    Phi = [[0]*n for _ in L]
    for i, j in itertools.combinations(range(k), 2):
        Phi[col[A[j]-A[i]]][j] += 1; Phi[col[A[j]-A[i]]][i] -= 1; Phi[col[B[j]-B[i]]][k+j] -= 1; Phi[col[B[j]-B[i]]][k+i] += 1
    kPhi = ker(Phi, n); c = len(L) - (n - len(kPhi))
    Ks = {}; hist = Counter()
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        rows = []
        for d, pb in zip(cles, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*n; r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; rows.append(r)
        K = ker(rows, n); hist[len(K)] += 1; Ks.setdefault(canon(K, n), K)
    dmax = max(hist); maxi = [K for K in Ks.values() if len(K) == dmax]
    somme = rref([v for K in Ks.values() for v in K], n)[0]
    return dict(A=A, B=B, ignore=False, k=k, nb_longueurs=len(L), c=c, dim_ker_Phi=len(kPhi), d_app=dmax - 2, nb_appariements=nb,
                hist=dict(sorted(hist.items())), nb_K_max_distincts=len(maxi),
                I=(len(kPhi) - c == n - len(L)),
                R=(len(maxi) == 1 and dmax == len(kPhi)),
                Rprime=(canon(somme, n) == canon(kPhi, n)))
def fibres(k, Dmax):
    def cl(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
    out = []
    for D in range(k - 1, Dmax + 1):
        groupes = defaultdict(set)
        for mid in itertools.combinations(range(1, D), k - 2):
            S = (0,) + mid + (D,); groupes[tuple(sorted(b - a for a, b in itertools.combinations(S, 2)))].add(cl(S))
        for g in groupes.values():
            if len(g) >= 2:
                g = sorted(g)
                for A, B in itertools.combinations(g, 2): out.append((list(A), list(B)))
    return out
if __name__ == "__main__":
    k, Dmax = int(sys.argv[1]), int(sys.argv[2]); res = []
    paires = fibres(k, Dmax); print(f"k={k} D≤{Dmax} : {len(paires)} paires non triviales", flush=True)
    for A, B in paires:
        r = etudier(A, B); res.append(r)
        if not r["ignore"] and not (r["I"] and r["R"] and r["Rprime"]): print("CONTRE-EXEMPLE", json.dumps(r), flush=True)
    t = [r for r in res if not r["ignore"]]
    bil = dict(k=k, Dmax=Dmax, paires=len(res), traitees=len(t), ignorees=len(res) - len(t),
               I=sum(r["I"] for r in t), R=sum(r["R"] for r in t), Rprime=sum(r["Rprime"] for r in t),
               d_app=dict(Counter(r["d_app"] for r in t)))
    print("BILAN", json.dumps(bil), flush=True)
    Path(f"resultats_contre_exemples_k{k}_D{Dmax}.json").write_text(json.dumps(dict(bilan=bil, paires=res), indent=1))
