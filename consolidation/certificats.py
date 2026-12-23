#!/usr/bin/env python3
"""Partie C — certificats rationnels explicites de I = I_{≤2} (90 cas singuliers, corpus bornés de la PR #43).
Convention : anneau Q[a_0..a_{r-1}] (a_i = coordonnée sur le i-ème vecteur de base_ker_Phi de cas_90.json) ; un monôme est la liste
triée (avec répétitions) des indices de variables, p. ex. [0,0,3] = a_0² a_3 ; les quadriques Q_j sont les P_{ℓ,2}|_T non nulles,
numérotées dans l'ordre de cas_90.json (champ I, q = 2).
Pour chaque générateur P = P_{ℓ,q}|_T avec q ≥ 3, certificat : liste de triplets (j, μ, c) avec  P = Σ c · μ · Q_j  exactement.
 - cas où toutes les classes fautives ont m_eff ≤ 2 : la classe ne fait intervenir que sa propre quadrique (Lemme N) ; le certificat
   numérique est quand même produit et vérifié.
Méthode : sélection d'une famille libre (rang modulo p = 2^61−1, nmod_mat), résolution exacte sur Q (fmpq_mat.solve), puis
VÉRIFICATION EXACTE COMPLÈTE sur Q de l'égalité polynomiale (indépendante de la sélection modulo p).
Sortie : certificats_quadratiques.json.gz."""
import json, gzip, itertools, math
from fractions import Fraction as Fr
from collections import defaultdict
from pathlib import Path
import flint
ICI = Path(__file__).resolve().parent
exec((ICI / "radical.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
PR = (1 << 61) - 1
def poly_vec(P, cols): 
    v = [Fr(0)]*len(cols)
    for mo, c in P.items(): v[cols[mo]] += c
    return v
sortie = []; bil = defaultdict(int)
for c in json.load(open(ICI / "cas_90.json")):
    A, B = c["A"], c["B"]; r0 = analyse(A, B); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
    assert [[str(x) for x in v] for v in base] == c["base_ker_Phi"]
    G, eA, eB = generateurs(A, B, base, r); G = [g for g in G if g["poly"]]
    Q = [g for g in G if g["q"] == 2]; certs = []
    for q in sorted({g["q"] for g in G if g["q"] >= 3}):
        mons = monomes(r, q); cols = {m: x for x, m in enumerate(mons)}; mus = monomes(r, q - 2)
        lab = [(j, mu) for j in range(len(Q)) for mu in mus]
        rows = [poly_vec(mult(Q[j]["poly"], {mu: Fr(1)}), cols) for j, mu in lab]
        # sélection d'une famille libre de lignes (mod p) et de colonnes pivots
        Mp = flint.nmod_mat([[int(x.numerator * pow(x.denominator, -1, PR) % PR) for x in row] for row in rows], PR)
        R, rg = Mp.transpose().rref()                     # colonnes pivots de Mp^T = lignes libres de M
        Rl = R.tolist(); libres = []; ligne = 0
        for col in range(len(rows)):
            if ligne < rg and int(Rl[ligne][col]) != 0: libres.append(col); ligne += 1
        Ms = flint.nmod_mat([[int(rows[i][x].numerator * pow(rows[i][x].denominator, -1, PR) % PR) for x in range(len(mons))] for i in libres], PR)
        R2, rg2 = Ms.rref(); R2l = R2.tolist(); pivc = []; ligne = 0
        for col in range(len(mons)):
            if ligne < rg2 and int(R2l[ligne][col]) != 0: pivc.append(col); ligne += 1
        Msq = flint.fmpq_mat(len(pivc), len(pivc), [flint.fmpq(rows[i][x].numerator, rows[i][x].denominator) for x in pivc for i in libres])
        for g in [g for g in G if g["q"] == q]:
            v = poly_vec(g["poly"], cols)
            sol = Msq.solve(flint.fmpq_mat(len(pivc), 1, [flint.fmpq(v[x].numerator, v[x].denominator) for x in pivc]))
            coef = [Fr(int(sol[i, 0].p), int(sol[i, 0].q)) for i in range(len(libres))]
            # vérification exacte complète
            tot = defaultdict(Fr)
            for cf, i in zip(coef, libres):
                if cf == 0: continue
                j, mu = lab[i]
                for mo, cc in mult(Q[j]["poly"], {mu: Fr(1)}).items(): tot[mo] += cf * cc
            ok = all(tot.get(mo, 0) == cc for mo, cc in g["poly"].items()) and all(cc == 0 or mo in g["poly"] for mo, cc in tot.items())
            assert ok, ("certificat faux", c["nom"], g["classe"], q)
            certs.append(dict(classe=g["classe"], q=q, termes=[[lab[i][0], list(lab[i][1]), str(cf)] for cf, i in zip(coef, libres) if cf != 0]))
            bil["generateurs_certifies"] += 1; bil["termes"] += len(certs[-1]["termes"])
    sortie.append(dict(cas=c["nom"], r=r, quadriques=[dict(classe=g["classe"]) for g in Q], certificats=certs))
    bil["cas"] += 1; print(c["nom"], "générateurs d'ordre ≥ 3 certifiés :", len(certs), flush=True)
with gzip.open(ICI / "certificats_quadratiques.json.gz", "wt", encoding="utf-8") as f: json.dump(dict(convention=__doc__, cas=sortie), f, ensure_ascii=False)
print("BILAN", dict(bil))
