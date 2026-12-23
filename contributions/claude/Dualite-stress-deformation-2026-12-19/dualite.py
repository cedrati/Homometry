#!/usr/bin/env python3
"""Dualité stress commun / déformation factorielle — moteur exact (Fractions).
Conventions (identiques aux PR #38/#39) : A, B triés, coordonnées (x_0..x_6, y_0..y_6) ∈ Q^14.
  L      : longueurs distinctes (triées) ; N_A[v,ℓ] = Σ_{e∋v, len e = ℓ} ±1 (+1 si v extrémité supérieure) ; idem N_B.
  Φ      : Q^14 -> Q^L, Φ(x,y)_ℓ = (N_A^T x - N_B^T y)_ℓ  (variation agrégée par classe de longueur).
  W_comm : ker Φ^T = ker [N_A ; N_B] (signe sans effet sur le noyau).
  M_σ    : lignes e_j - e_i - (f_l - f_k), une par arête de A ; K_σ = ker M_σ ; W_σ = ker M_σ^T.
  V_F    : Im Θ_F + <1_A,1_B> pour chaque choix admissible F = f·R (moteur PR #27, deps/noyau_theta.py), exprimé
           dans les coordonnées de (A,B) (réflexion de B appliquée si nécessaire, comme dans la PR #39).
Sorties par paire : dimensions, inclusions et égalités testées (voir RAPPORT)."""
import json, itertools, random, sys, time
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dapp_independant.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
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
def rg(rows, n): return len(rref(rows, n)[0]) if rows else 0
def ker(rows, n):
    if not rows: return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    R, piv = rref(rows, n); B = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        B.append(v)
    return B
def canon(rows, n): return tuple(map(tuple, rref(rows, n)[0]))       # forme échelonnée réduite = identifiant d'un sous-espace
def egal(U, V, n): return canon(U, n) == canon(V, n)
def inclus(U, V, n): return rg(V, n) == rg(V + U, n)
def inter(U, V, n): return ker(ker(U, n) + ker(V, n), n) if U and V else []   # U ∩ V = (U^⊥ + V^⊥)^⊥
def matrices(A, B):
    L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: n for n, l in enumerate(L)}
    def N(X):
        M = [[0]*len(L) for _ in range(7)]
        for i, j in itertools.combinations(range(7), 2): M[j][col[X[j]-X[i]]] += 1; M[i][col[X[j]-X[i]]] -= 1
        return M
    NA, NB = N(A), N(B)
    Phi = [[NA[v][l] for v in range(7)] + [-NB[v][l] for v in range(7)] for l in range(len(L))]
    return L, NA, NB, Phi
def appariements(A, B):
    k = 7; dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2): dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    cles = sorted(dA)
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        rows = []
        for d, pb in zip(cles, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*14; r[j] += 1; r[i] -= 1; r[7+l] -= 1; r[7+kk] += 1; rows.append(r)
        yield rows
def espaces_factoriels(A, B):
    """liste des V_F (bases dans Q^14, coordonnées de (A,B)) pour chaque choix admissible F"""
    fib = fibre_factorisee(A, B); B0 = sorted(B); Pa = NT["Pol"]({a: 1 for a in A})
    facs = [NT["parse"](g) for g, e, _, _ in fib["facteurs"]]; fa = []; Q = Pa
    for f in facs:
        while True:
            q = NT["divmod_exact"](Q, f)
            if q is None: break
            fa.append(f); Q = q
    nonrec = [f for f in fa if not NT["is_recip"](f)]; rec = [f for f in fa if NT["is_recip"](f)]
    un = [Fr(1)]*7 + [Fr(0)]*7; unB = [Fr(0)]*7 + [Fr(1)]*7; vus = set(); out = []
    for f in sorted(set(nonrec), key=lambda p: sorted(p.d.items())):
        for m in range(len(rec) + 1):
            for sub in itertools.combinations(range(len(rec)), m):
                F = f
                for i in sub: F = F * rec[i]
                G = NT["divmod_exact"](Pa, F)
                if G is None: continue
                PB = F.rev() * G
                if not (all(v == 1 for v in PB.d.values()) and len(PB.d) == 7): continue
                cle = tuple(sorted(F.d.items()))
                if cle in vus: continue
                vus.add(cle); e = NT["etude"](F, G); img = e["img"]; pb = e["ptsB"]
                if [v - pb[0] for v in pb] != [b - B0[0] for b in B0]: img = [row[:7] + [-v for v in reversed(row[7:])] for row in img]
                out.append(dict(degF=F.deg(), base=[list(map(Fr, r)) for r in img] + [un, unB]))
    return out
def etudier(A, B):
    n = 14; L, NA, NB, Phi = matrices(A, B)
    Wc = ker(NA + NB, len(L))
    kPhi = ker(Phi, n); rPhi = rg(Phi, n)
    Ks = []; dims = Counter(); Wdims = Counter(); Ksig = {}
    for rows in appariements(A, B):
        K = ker(rows, n); Ks.append(K); dims[len(K)] += 1
        Ksig.setdefault(canon(K, n), len(K))
    dmax = max(dims); Kmax = {c for c, d in Ksig.items() if d == dmax}
    Ksum = rref([v for K in Ks for v in K], n)[0]; Kint = Ks[0]
    for K in Ks[1:]:
        Kint = inter(Kint, K, n)
        if not Kint: break
    VF = espaces_factoriels(A, B)
    res = dict(A=A, B=B, nb_longueurs=len(L), multiplicites=sorted(Counter(b - a for a, b in itertools.combinations(A, 2)).values(), reverse=True),
               dim_W_commun=len(Wc), rang_Phi=rPhi, dim_ker_Phi=len(kPhi),
               maxwell_collapse=(len(kPhi) - len(Wc) == n - len(L)),
               nb_appariements=len(Ks), hist_dim_K_sigma=dict(sorted(dims.items())), dim_K_max=dmax, nb_sous_espaces_K_max_distincts=len(Kmax),
               nb_sigma_max=dims[dmax], dim_K_somme=len(Ksum), dim_K_inter=len(Kint),
               K_somme_egal_ker_Phi=(len(Ksum) == len(kPhi) and inclus(Ksum, kPhi, n)),
               tout_K_sigma_dans_ker_Phi=all(inclus(K, kPhi, n) for K in Ks),
               choix=[])
    for V in VF:
        b = V["base"]; d = rg(b, n); cV = canon(b, n)
        res["choix"].append(dict(degF=V["degF"], dim_V_fact=d, d_fact=d - 2, V_dans_ker_Phi=inclus(b, kPhi, n),
                                 V_egal_un_K_sigma_max=(cV in Kmax), V_egal_un_K_sigma=(cV in Ksig),
                                 V_egal_K_inter=egal(b, Kint, n) if Kint else False, V_contient_K_inter=inclus(Kint, b, n) if Kint else True,
                                 codim_V_dans_ker_Phi=len(kPhi) - d))
    Vs = rref([v for V in VF for v in V["base"]], n)[0]
    res["dim_somme_V_fact"] = len(Vs); res["somme_V_egal_K_somme"] = egal(Vs, Ksum, n)
    res["somme_K_max_egal_somme_V"] = egal(rref([list(r) for c in Kmax for r in c], n)[0], Vs, n)
    return res
def corpus(nom):
    if nom == "109":
        return [(sorted(f["representatives"][0]), sorted(f["representatives"][1])) for f in json.load(open(ICI / "fibres_ambigues_k7_D26_45.json"))["fibres"]]
    z = []
    for line in open(ICI / "deps" / "z7b_6_112.txt"):
        s = [sorted(map(int, t.split())) for t in line.strip().split(";") if t.strip()]; z.append((max(s[0]), s[0], s[1]))
    return [(a, b) for D, a, b in z if 46 <= D <= 60]
if __name__ == "__main__":
    nom = sys.argv[1]; out = []
    for idx, (A, B) in enumerate(corpus(nom)):
        t = time.time(); r = etudier(A, B); r["indice1"] = idx + 1; out.append(r)
        print(idx + 1, A, "|L|", r["nb_longueurs"], "c", r["dim_W_commun"], "kerΦ", r["dim_ker_Phi"], "Kmax", r["dim_K_max"], "K+", r["dim_K_somme"], "K∩", r["dim_K_inter"],
              "K+=kerΦ", r["K_somme_egal_ker_Phi"], "V:", [(c["dim_V_fact"], c["V_egal_un_K_sigma_max"]) for c in r["choix"]], f"{time.time()-t:.1f}s", flush=True)
    Path(f"resultats_dualite_{nom}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str))
