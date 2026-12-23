#!/usr/bin/env python3
"""Exporte, pour les 90 paires singulières (corpus bornés de la PR #43), les idéaux du Théorème R vers Singular :
I (P_{ℓ,q}|_T, 2 ≤ q ≤ m_ℓ), I2 (q = 2 seulement), J_nous (générateurs de l'idéal de la réunion des branches calculés par nos
moteurs, degré ≤ b), et nos branches sous forme d'idéaux premiers linéaires P_i = (d·a : d ∈ D_i).
Convention : anneau Q[a(1..r)], a(i+1) = coordonnée sur le i-ème vecteur de la base de ker Φ produite par moteurs/branches.py
(forme échelonnée réduite, variables libres dans l'ordre croissant). Ordre monomial dp (degrevlex) pour Singular."""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
ICI = Path(__file__).resolve().parent

exec((ICI / "radical.py").read_text().rsplit("if __name__ == \"__main__\":", 1)[0])
def s_coef(c): return f"({c.numerator}/{c.denominator})" if c.denominator != 1 else f"({c.numerator})"
def s_poly(P):
    if not P: return "0"
    termes = []
    for mo, c in sorted(P.items()):
        m = "*".join(f"a({i+1})" for i in mo) if mo else "1"
        termes.append(f"{s_coef(c)}*{m}")
    return "+".join(termes)
def s_lin(d): return s_poly({(i,): c for i, c in enumerate(d) if c != 0})
cas = []
for n in ("k8", "k9", "k10"):
    for p in json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]:
        if p["lisse"]: continue
        A, B = p["A"], p["B"]; r0 = analyse(A, B, True); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
        G, eA, eB = generateurs(A, B, base, r)
        Ds = [[tuple(Fr(x) for x in row) for row in D] for D in r0["branches_D"]]
        Ks = [noyau(D, r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)] for D in Ds]
        gensJ = generateurs_J(Ks, r, len(Ks))
        nom = f"{n}_{'_'.join(map(str, A))}"
        cas.append(dict(nom=nom, corpus=n, A=A, B=B, r=r, nb_branches=len(Ks), type_PR43=r0["type"],
                        base_ker_Phi=[[str(x) for x in v] for v in base],
                        I=[dict(classe=g["classe"], m=g["m"], q=g["q"], poly=s_poly(g["poly"])) for g in G if g["poly"]],
                        J_nous=[dict(degre=d, poly=s_poly(g)) for g, d in gensJ],
                        branches_premiers=[[s_lin(d) for d in D] for D in Ds]))
        I = ",".join(g["poly"] for g in cas[-1]["I"]) or "0"; I2 = ",".join(g["poly"] for g in cas[-1]["I"] if g["q"] == 2) or "0"
        Jn = ",".join(g["poly"] for g in cas[-1]["J_nous"]) or "0"
        prem = "\n".join(f"P[{i+1}] = ideal({','.join(D) if D else '0'});" for i, D in enumerate(cas[-1]["branches_premiers"]))
        (ICI / "singular" / f"{nom}.sing").write_text(f"""// généré par singular_export.py — {nom}
LIB "primdec.lib";
ring R = 0,(a(1..{r})),dp;
option(redSB);
ideal I = {I};
ideal I2 = {I2};
ideal Jn = {Jn};
list P; {prem}
ideal sI = std(I); ideal sI2 = std(I2);
int egal_I_I2 = (size(reduce(I, sI2)) == 0) && (size(reduce(I2, sI)) == 0);
ideal Rad = radical(I); ideal sRad = std(Rad); ideal sJn = std(Jn);
int egal_rad_Jn = (size(reduce(Rad, sJn)) == 0) && (size(reduce(Jn, sRad)) == 0);
int I_radical = (size(reduce(Rad, sI)) == 0);
list mins = minAssGTZ(I);
int nmin = size(mins); int nb = size(P); int corresp = 0; int i; int j;
for (i = 1; i <= nmin; i++) {{ for (j = 1; j <= nb; j++) {{ if ((size(reduce(mins[i], std(P[j]))) == 0) && (size(reduce(P[j], std(mins[i]))) == 0)) {{ corresp++; }} }} }}
list pd = primdecGTZ(I);
int nass = size(pd); int nemb = 0; int estmin;
for (i = 1; i <= nass; i++) {{ estmin = 0; for (j = 1; j <= nmin; j++) {{ if ((size(reduce(pd[i][2], std(mins[j]))) == 0) && (size(reduce(mins[j], std(pd[i][2]))) == 0)) {{ estmin = 1; }} }} if (estmin == 0) {{ nemb++; }} }}
int s = 0; int trouve = 0; ideal Rs = Rad;
for (i = 1; (i <= 6) && (trouve == 0); i++) {{ if (i > 1) {{ Rs = std(Rs * Rad); }} if (size(reduce(Rs, sI)) == 0) {{ s = i; trouve = 1; }} }}
print("RESULTAT nom={nom}");
print("dim_krull=" + string(dim(sI)));
print("egal_I_I2=" + string(egal_I_I2));
print("egal_rad_Jn=" + string(egal_rad_Jn));
print("I_radical=" + string(I_radical));
print("nb_premiers_minimaux=" + string(nmin));
print("nb_branches_nous=" + string(nb));
print("correspondances_premiers_branches=" + string(corresp));
print("nb_composantes_primaires=" + string(nass));
print("nb_premiers_immerges=" + string(nemb));
print("indice_nilradical=" + string(s));
list pd2 = primdecSY(I); int nemb2 = 0;
for (i = 1; i <= size(pd2); i++) {{ estmin = 0; for (j = 1; j <= nmin; j++) {{ if ((size(reduce(pd2[i][2], std(mins[j]))) == 0) && (size(reduce(mins[j], std(pd2[i][2]))) == 0)) {{ estmin = 1; }} }} if (estmin == 0) {{ nemb2++; }} }}
print("nb_composantes_primaires_SY=" + string(size(pd2)));
print("nb_premiers_immerges_SY=" + string(nemb2));
string ass = ""; for (i = 1; i <= nass; i++) {{ ass = ass + "[dim " + string(dim(std(pd[i][2]))) + "]"; }} print("dims_premiers_associes=" + ass);
quit;
""")
Path("cas_90.json").write_text(json.dumps(cas, ensure_ascii=False, indent=1))
print(len(cas), "cas exportés")
