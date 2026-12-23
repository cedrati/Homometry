#!/usr/bin/env python3
"""Identifie les premiers immergés : sont-ils l'idéal de T3 = <1_A, 1_B, (A,B)> (translations + dilatation commune),
exprimé dans les coordonnées a de ker Φ ? Écrit un script Singular par cas à premier immergé et compare (Singular)."""
import json, subprocess, os, glob
from fractions import Fraction as Fr
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "singular_export.py").read_text().split("cas = []")[0])
S = os.environ.get("SINGULAR") or next(iter(glob.glob("/usr/local/lib/python3*/dist-packages/sage_wheels/bin/Singular")), None)
SG = {d["cas"]: d for d in json.load(open(ICI / "resultats_singular.json"))["cas"]}
out = []
for c in json.load(open(ICI / "cas_90.json")):
    d = SG[c["nom"]]
    if d.get("delai_depasse") or d.get("exclu_par_defaut") or d.get("nb_premiers_immerges", 0) == 0: continue
    A, B, r = c["A"], c["B"], c["r"]; k = len(A); base = [[Fr(x) for x in v] for v in c["base_ker_Phi"]]
    T3 = [[Fr(1)]*k + [Fr(0)]*k, [Fr(0)]*k + [Fr(1)]*k, [Fr(a) for a in A] + [Fr(b) for b in B]]
    coords = []
    for w in T3:
        sol = noyau([[base[i][x] for i in range(r)] + [-w[x]] for x in range(2*k)], r + 1)
        s = [v for v in sol if v[-1] != 0][0]; coords.append([x / s[-1] for x in s[:-1]])
    lin = noyau(coords, r)                                   # formes linéaires nulles sur T3
    IT3 = ",".join(s_lin(l) for l in lin)
    script = (ICI / "singular" / f"{c['nom']}.sing").read_text().split("ideal sI = std(I)")[0] + f"""
ideal T3 = {IT3};
list pd = primdecGTZ(I); list mins = minAssGTZ(I); int i; int j; int estmin; int egalT3 = 0; int nemb = 0;
for (i = 1; i <= size(pd); i++) {{ estmin = 0; for (j = 1; j <= size(mins); j++) {{ if ((size(reduce(pd[i][2], std(mins[j]))) == 0) && (size(reduce(mins[j], std(pd[i][2]))) == 0)) {{ estmin = 1; }} }}
  if (estmin == 0) {{ nemb++; if ((size(reduce(pd[i][2], std(T3))) == 0) && (size(reduce(T3, std(pd[i][2]))) == 0)) {{ egalT3++; }} }} }}
print("immerges=" + string(nemb)); print("immerges_egaux_T3=" + string(egalT3));
quit;
"""
    o = subprocess.run([S, "-q"], input=script, capture_output=True, text=True, timeout=600).stdout
    v = dict(x.split("=") for x in o.split() if "=" in x); v = {a: int(b) for a, b in v.items()}
    out.append(dict(cas=c["nom"], **v)); print(c["nom"], v, flush=True)
print("BILAN : premiers immergés égaux à l'idéal de T3 :", sum(o["immerges_egaux_T3"] for o in out), "/", sum(o["immerges"] for o in out))
Path("resultats_immerges_T3.json").write_text(json.dumps(out, indent=1))
