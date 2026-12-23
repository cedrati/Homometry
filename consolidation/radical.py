#!/usr/bin/env python3
"""Certificats d'appartenance au radical (90 paires singulières, corpus bornés de la PR #43).
Pour un générateur g de J = idéal de ∪ K_σ (générateurs choisis degré par degré, d ≤ b, Derksen–Sidman) :
  s_2(g) = min{ s : g^s ∈ I_{≤2} }   (I_{≤2} = idéal des seules P_{ℓ,2}|_T)       — test d'appartenance exact par rang (flint) ;
  s(g)   = min{ s : g^s ∈ I }         (I = idéal complet, ordres q ≤ m_ℓ)          — exposant de nilpotence de g dans O_{H,p}.
Conséquences [D] : si s_2(g) < ∞ pour tous les générateurs, V(I_{≤2}) ⊆ V(J) = ∪K_σ : les quadriques suffisent ensemblistement.
s(g) = 1 pour tout g ⇔ J ⊆ I ⇔ réduit (Théorème R) ; s(g) ≥ 2 pour g ∈ J_1 mesure l'épaisseur du défaut tangent.
Recherche bornée : degré de g^s ≤ DEGMAX ; au-delà « > borne » (non décidé)."""
import itertools, json, math
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "reduction.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
DEGMAX = 6
def mult(f, g):
    h = defaultdict(Fr)
    for m1, c1 in f.items():
        for m2, c2 in g.items(): h[tuple(sorted(m1 + m2))] += c1 * c2
    return {m: c for m, c in h.items() if c != 0}
def vec(f, r, d):
    cols = {mo: x for x, mo in enumerate(monomes(r, d))}; v = [Fr(0)]*len(cols)
    for mo, c in f.items(): v[cols[mo]] += c
    return v
def appartient(f, G, r, d, cache):
    if d not in cache:
        rows, nc = espace_I(G, r, d); cache[d] = (rows, rang(rows, nc), nc)
    rows, rg0, nc = cache[d]
    return rang(rows + [vec(f, r, d)], nc) == rg0
def generateurs_J(Ks, r, b):
    gens = []; 
    for d in range(1, b + 1):
        Jc, nc = contraintes_J(Ks, r, d)
        base = noyau(Jc, nc) if Jc else [tuple(Fr(int(i == j)) for j in range(nc)) for i in range(nc)]
        mons = monomes(r, d)
        # sous-espace engendré par les générateurs de degré < d multipliés par des monômes
        bas = []
        for g, dg in gens:
            for mu in monomes(r, d - dg): bas.append(vec(mult(g, {mu: Fr(1)}), r, d))
        rg = rang(bas, nc) if bas else 0
        for v in base:
            if rang(bas + [list(v)], nc) > rg:
                bas.append(list(v)); rg += 1; gens.append(({mons[x]: c for x, c in enumerate(v) if c != 0}, d))
    return gens
def etude_rad(A, B):
    r0 = analyse(A, B, True); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
    G, eA, eB = generateurs(A, B, base, r); G2 = [g for g in G if g["q"] == 2]
    Ds = [[tuple(Fr(x) for x in row) for row in D] for D in r0["branches_D"]]
    Ks = [noyau(D, r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)] for D in Ds]
    b = len(Ks); gens = generateurs_J(Ks, r, b); c2, cI = {}, {}; out = []
    for g, d in gens:
        s2 = sI = None; pw = {(): Fr(1)}
        for s in range(1, DEGMAX // d + 1):
            pw = mult(pw, g)
            if sI is None and appartient(pw, G, r, d*s, cI): sI = s
            if s2 is None and appartient(pw, G2, r, d*s, c2): s2 = s
            if sI is not None and s2 is not None: break
        out.append(dict(degre=d, s_quadriques=s2, s_complet=sI))
    quad_ok = all(o["s_quadriques"] is not None for o in out)
    return dict(A=A, B=B, k=k, r=r, type_PR43=r0["type"], nb_branches=b, generateurs_J=out,
                quadriques_suffisent=("oui [certificat]" if quad_ok else "non décidé (borne de degré atteinte)"),
                reduit_par_s=all(o["s_complet"] == 1 for o in out),
                nilpotence_defaut_tangent=sorted({o["s_complet"] for o in out if o["degre"] == 1}) if any(o["degre"] == 1 for o in out) else [])
if __name__ == "__main__":
    res = []
    for n in ("k8", "k9", "k10"):
        for p in json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]:
            if p["lisse"]: continue
            e = etude_rad(p["A"], p["B"]); e["corpus"] = n; res.append(e)
            print(n, e["A"], e["type_PR43"], "| quadriques :", e["quadriques_suffisent"], "| réduit (s=1) :", e["reduit_par_s"], "| nilpotence J_1 :", e["nilpotence_defaut_tangent"],
                  "|", [(o["degre"], o["s_quadriques"], o["s_complet"]) for o in e["generateurs_J"]], flush=True)
    bil = dict(paires=len(res), quadriques=dict(Counter(e["quadriques_suffisent"] for e in res)),
               nilpotence=dict(Counter(str(e["nilpotence_defaut_tangent"]) for e in res)),
               par_type={f"{t} | {q}": c for (t, q), c in sorted(Counter((e["type_PR43"], e["quadriques_suffisent"]) for e in res).items())})
    print("BILAN", json.dumps(bil, ensure_ascii=False, indent=1))
    Path("resultats_radical.json").write_text(json.dumps(dict(bilan=bil, paires=res), ensure_ascii=False, indent=1))
