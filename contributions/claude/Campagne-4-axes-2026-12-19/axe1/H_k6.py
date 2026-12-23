#!/usr/bin/env python3
"""Axe 1 — exceptions à (H) pour la famille k = 6 et test du Théorème 3′ aux points admissibles qui violent (H).
Énumération directe : xi ∈ [-B,B]^4 (évaluation des formes de base de Λ), exposants spécialisés = co · xi.
Pour chaque point : admissibilité (6 points distincts dans A et B, paire non triviale) ; (H1) injectivité sur
supp F_U, supp G_U ; (H2) égalité des partitions des couples (s,t) (spécialisée vs universelle) dans F_U·G_U et F_U^∨·G_U.
Aux points admissibles violant (H) : D_fact (moteur rationnel noyau_theta, tous les choix f·R) vs d_app."""
import json, itertools, sys
import sympy as sp
sys.path.insert(0, "/home/claude/autocorr"); sys.path.insert(0, "/home/claude/formal")
from autocorr_fibres import fibre
src = open("/home/claude/formal/noyau_theta.py").read().split('if __name__ == "__main__":')[0]; NT = {}; exec(src, NT)
d = json.load(open("univ_k6.json")); rk = d["rk"]; coords = d["coords"]
X = sp.symbols(f"X0:{rk}")
def termes(expr):
    P = sp.Poly(sp.expand(expr), *X); return {tuple(m): int(c) for m, c in P.terms()}
FU = termes(sp.sympify(d["FU"], locals={f"X{i}": X[i] for i in range(rk)}))
GU = termes(sp.sympify(d["G"], locals={f"X{i}": X[i] for i in range(rk)}))
SF, SG = sorted(FU), sorted(GU)
add = lambda a, b: tuple(x+y for x, y in zip(a, b)); neg = lambda a: tuple(-x for x in a)
def partition(refl, val):
    lab = {}; out = []
    for s in SF:
        for t in SG:
            e = val(add(neg(s) if refl else s, t)); out.append(lab.setdefault(e, len(lab)))
    return tuple(out)
univ = [partition(r, lambda e: e) for r in (False, True)]
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
B = int(sys.argv[1]); viol_adm = {}; nb = nadm = nviol = 0
for xi in itertools.product(range(-B, B+1), repeat=rk):
    val = lambda e: sum(a*b for a, b in zip(e, xi))
    A = [val(c) for c in coords[:6]]; Bv = [val(c) for c in coords[6:]]
    nb += 1
    if len(set(A)) < 6 or len(set(Bv)) < 6 or canon(A) == canon(Bv): continue
    nadm += 1
    h1 = len({val(s) for s in SF}) == len(SF) and len({val(t) for t in SG}) == len(SG)
    h2 = all(partition(r, val) == univ[i] for i, r in enumerate((False, True)))
    if h1 and h2: continue
    nviol += 1
    key = tuple(sorted([canon(A), canon(Bv)]))
    g = 0
    for v in key[0] + key[1]: g = __import__('math').gcd(g, v)
    key = tuple(tuple(v//g for v in S) for S in key)
    viol_adm.setdefault(key, xi)
print(f"B={B} : points={nb} admissibles={nadm} admissibles violant (H)={nviol} ; paires distinctes (à dilatation près) = {len(viol_adm)}")
res = []
for key, xi in sorted(viol_adm.items()):
    A, Bv = list(key[0]), list(key[1])
    f = fibre(A); f.update({"type": "k6 viol H", "nom": str(xi), "B_attendu": Bv})
    o = NT["instance"](f)
    dmax = max(c["d_fact"] for c in o["choix"]) if o["choix"] else None
    res.append((key, xi, o["d_app"], dmax, len(f["classes"])))
    print(f"   A={A} B={Bv} xi={xi} : d_app={o['d_app']} D_fact={dmax} classes_fibre={len(f['classes'])}")
json.dump([dict(A=list(k[0]), B=list(k[1]), xi=list(x), d_app=da, D_fact=dm, classes=cl) for k, x, da, dm, cl in res],
          open(f"sortie_H_k6_B{B}.json", "w"), indent=1)
