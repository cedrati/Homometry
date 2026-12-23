#!/usr/bin/env python3
"""PR « comparaison intrinsèque d_app / D_fact » — Étapes 1 à 4, sur les 109 fibres de la PR #34.
Entrée : fibres_ambigues_k7_D26_45.json, REGÉNÉRÉ par l'énumérateur C++ de la PR #34 (src34/, commit dans
src34/COMMIT_PR34.txt) ; aucun résultat intermédiaire de la PR #36 n'est lu.
ÉTAPE 1 (d_app, moteur indépendant) : arithmétique entière pure (élimination fraction-free), code écrit pour ce fichier.
  - distances : 21 différences positives de A et de B (étiquettes croissantes), égalité des multiensembles vérifiée ;
  - appariements : bijections entre occurrences de distances égales (∏ m_d!) ; SIGNES : pour i<j et k<l, a_j-a_i > 0 et
    b_l-b_k > 0, donc l'égalité signée a_j-a_i = ε (b_l-b_k) impose ε = +1 [D] ; l'orientation opposée (l,k) donne la
    même ligne au signe près. Contrôle : on refait le calcul avec le partenaire réfléchi D-B (ε global opposé) ;
  - ligne de M_σ : e_j - e_i - (f_l - f_k) ; dim ker_Q = 14 - rang ; d_app = max_σ dim ker - 2 ;
  - témoin : un σ maximal (liste des couples apariés) et une base entière de son noyau.
ÉTAPE 2 (comparaison) : D_fact recalculé par le moteur rationnel de la PR #27 (deps/noyau_theta.py, définition
  intrinsèque dim(Im Θ + <1_A,1_B>) - 2, maximum sur les choix f·R), puis comparé à d_app ; et comparé aux valeurs
  publiées dans la PR #36 (D_fact = 1 exactement pour 7 représentants listés, 2 ailleurs).
ÉTAPE 4 (mécanisme) : pour le choix réalisant D_fact, égalité des ESPACES Im Θ + <1_A,1_B> = ker M_σ (et pas seulement
  des dimensions), dim ker Θ, connexité du graphe biparti des coïncidences (critère du Théorème 2(a)), et appartenance
  de la paire à F1 (paramètres (u,c)) ou à une dilatation d'un sporadique."""
import json, itertools, math, sys, time
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
# ------------------------------------------------------------------ algèbre linéaire entière (indépendante)
def rang_entier(rows):
    M = [list(r) for r in rows]; r = 0; n = len(M[0]) if M else 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                a, b = M[i][c], M[r][c]; M[i] = [x*b - y*a for x, y in zip(M[i], M[r])]
                g = math.gcd(*M[i]) or 1; M[i] = [x // g for x in M[i]]
        r += 1
    return r
def noyau_entier(rows, n):
    """base entière (primitive) du noyau rationnel, par forme échelonnée réduite en fractions"""
    M = [[Fr(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v / pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    base = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(M[:r], piv): v[pc] = -row[f]
        L = 1
        for x in v: L = L * x.denominator // math.gcd(L, x.denominator)
        w = [int(x * L) for x in v]; g = 0
        for x in w: g = math.gcd(g, x)
        base.append([x // g for x in w])
    return base
def d_app(A, B):
    k = len(A); dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2):
        dA[A[j] - A[i]].append((i, j)); dB[B[j] - B[i]].append((i, j))
    assert sorted((d, len(v)) for d, v in dA.items()) == sorted((d, len(v)) for d, v in dB.items()), "multiensembles différents"
    cles = sorted(dA); best = -1; temoin = None; nb = 0; hist = Counter()
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        rows = []; sig = []
        for d, pb in zip(cles, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*(2*k); r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; rows.append(r); sig.append(((i, j), (kk, l)))
        nb += 1; dimk = 2*k - rang_entier(rows); hist[dimk] += 1
        if dimk > best: best = dimk; temoin = (sig, rows)
    return best - 2, nb, dict(hist), temoin, {d: len(v) for d, v in dA.items()}
# ------------------------------------------------------------------ D_fact (moteur PR #27) et reconnaissance
NT = {}; exec((ICI / "deps" / "noyau_theta.py").read_text().split('if __name__ == "__main__":')[0], NT)
import sympy as sp
x = sp.symbols('x')
def fibre_factorisee(A, B):
    P = sp.Poly(sum(x**a for a in A), x); d = P.degree()
    H = sp.Poly(sp.expand(P.as_expr() * x**d * P.as_expr().subs(x, 1/x)), x)
    c, fl = sp.factor_list(H.as_expr())
    fac = [[str(sp.Poly(g, x).monic().as_expr() if sp.Poly(g, x).LC() > 0 else (-sp.Poly(g, x)).as_expr()), e, True, []] for g, e in fl]
    return {"A": A, "B_attendu": B, "facteurs": fac, "nom": str(A), "type": "fibre"}
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
def famille(A, B):
    D = max(A); cA = {canon(A), canon(B)}
    for i, (S, T) in enumerate(SPO):
        for lam in range(1, D // max(S) + 1):
            if {canon([lam*v for v in S]), canon([lam*v for v in T])} == cA: return f"sporadique S{i+1} × {lam}"
    for u in range(1, D // 6 + 2):
        for c in range(-D, D + 1):
            if math.gcd(u, abs(c)) != 1 and not (u == 1): pass
            a = [0, u, 3*u, 6*u, c, c+u, c+5*u]; b = [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]
            if len(set(a)) < 7 or max(a) - min(a) != D: continue
            if {canon(a), canon(b)} == cA: return f"F1 (u,c)=({u},{c})"
    return "AUTRE"
def graphe_connexe(F, G):
    SF, SG = sorted(F.d), sorted(G.d); adj = defaultdict(set)
    for refl in (False, True):
        grp = defaultdict(list)
        for i, s in enumerate(SF):
            e = (SF[0] + SF[-1] - s) if refl else s
            for j, t in enumerate(SG): grp[e + t].append((i, j))
        for e, mem in grp.items():
            if sum(F.d[SF[i]] * G.d[SG[j]] for i, j in mem) == 1:
                for i, j in mem: adj[("F", i)].add(("G", j)); adj[("G", j)].add(("F", i))
    noeuds = [("F", i) for i in range(len(SF))] + [("G", j) for j in range(len(SG))]
    vu = {noeuds[0]}; pile = [noeuds[0]]
    while pile:
        u = pile.pop()
        for v in adj[u]:
            if v not in vu: vu.add(v); pile.append(v)
    return len(vu) == len(noeuds)
# ------------------------------------------------------------------ campagne
PR36_DF1 = [[0,2,14,18,22,24,30],[0,4,6,14,18,20,30],[0,2,10,20,24,26,32],[0,4,8,14,22,24,34],[0,3,15,21,24,30,36],[0,3,21,27,33,36,45],[0,6,21,24,27,36,45]]
def campagne(fibres, sortie):
    res = []
    for idx, f in enumerate(fibres):
        A, B = sorted(f["representatives"][0]), sorted(f["representatives"][1])
        t0 = time.time()
        da, nb, hist, (sig, rows), prof = d_app(A, B)
        D = max(B); Br = sorted(D - b for b in B)
        da_r = d_app(A, Br)[0]
        t1 = time.time()
        fib = fibre_factorisee(A, B); o = NT["instance"](fib)
        Df = max(c["d_fact"] for c in o["choix"]) if o["choix"] else None
        meil = [c for c in o["choix"] if c["d_fact"] == Df]
        egal_espaces = any(c["egal_noyau_max"] for c in meil)
        dker = sorted({c["dimKer"] for c in o["choix"]})
        # connexité pour un choix maximal : on reconstruit F,G
        Pa = NT["Pol"]({a: 1 for a in A}); conn = None
        for g, e, _, _ in fib["facteurs"]:
            Fp = NT["parse"](g)
            if NT["is_recip"](Fp): continue
            Gq = NT["divmod_exact"](Pa, Fp)
            if Gq is None: continue
            PB = Fp.rev() * Gq
            if all(v == 1 for v in PB.d.values()) and len(PB.d) == 7: conn = graphe_connexe(Fp, Gq); break
        t2 = time.time()
        pr36 = 1 if any(canon(A) == canon(r) or canon(B) == canon(r) for r in PR36_DF1) else 2
        res.append(dict(indice0=idx, D=max(A), A=A, B=B, d_app=da, d_app_B_reflechi=da_r, D_fact=Df, D_fact_PR36=pr36,
                        appariements=nb, histogramme_dim_noyaux=hist, profil=dict(Counter(prof.values())),
                        egalite_des_espaces=egal_espaces, dims_ker_theta=dker, graphe_biparti_connexe=conn,
                        famille=famille(A, B), temoin_sigma=sig, temoin_base_noyau=noyau_entier(rows, 14),
                        temps_dapp_s=round(t1 - t0, 3), temps_dfact_s=round(t2 - t1, 3)))
        print(f"{idx:3d} D={max(A):2d} d_app={da} (réfl. {da_r}) D_fact={Df} PR36={pr36} σ={nb:5d} espaces_égaux={egal_espaces} "
              f"kerΘ={dker} connexe={conn} {res[-1]['famille']}", flush=True)
    Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return res
if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "fibres_ambigues_k7_D26_45.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "resultats_109.json"
    fibres = json.load(open(src))["fibres"]
    campagne(fibres, out)
