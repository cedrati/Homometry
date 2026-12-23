#!/usr/bin/env python3
"""Contrôle-jouet de l'étape locale du Théorème R (NE REMPLACE PAS LA PREUVE) : en (d, d), avec d à coordonnées répétées, le germe de
A^N ×_{A^N/S_N} A^N (équations p_j(x) = p_j(y), j ≤ N) coïncide-t-il avec celui de A^N ×_{A^N/G_d} A^N (sommes de puissances
par bloc, G_d = stabilisateur) ? Calcul Singular en ordre LOCAL (ds) après translation au point : égalité des idéaux dans l'anneau
local, testée par réduction mutuelle sur des bases standard. Cas : d = (1,1,2), (1,1,1,2), (1,1,2,2), (0,0,1,3)."""
import subprocess, os, glob, json
from pathlib import Path
S = os.environ.get("SINGULAR") or next(iter(glob.glob("/usr/local/lib/python3*/dist-packages/sage_wheels/bin/Singular")), None)
res = []
for d in [tuple(map(int, x.split(","))) for x in os.environ.get("POINTS_JOUET", "1,1,2;1,1,1,2;1,1,2,2;0,0,1,3").split(";")]:
    N = len(d); X = [f"x({i+1})" for i in range(N)]; Y = [f"y({i+1})" for i in range(N)]
    sx = [f"({d[i]}+{X[i]})" for i in range(N)]; sy = [f"({d[i]}+{Y[i]})" for i in range(N)]
    glob_ = [f"({'+'.join(f'{a}^{j}' for a in sx)})-({'+'.join(f'{b}^{j}' for b in sy)})" for j in range(1, N + 1)]
    blocs = {}
    for i, v in enumerate(d): blocs.setdefault(v, []).append(i)
    loc = [f"({'+'.join(f'{X[i]}^{j}' for i in idx)})-({'+'.join(f'{Y[i]}^{j}' for i in idx)})" for idx in blocs.values() for j in range(1, len(idx) + 1)]
    sc = f"""ring R = 0,(x(1..{N}),y(1..{N})),ds;
ideal G = {','.join(glob_)}; ideal Lc = {','.join(loc)};
ideal sG = std(G); ideal sL = std(Lc);
print("egal=" + string((size(reduce(G, sL)) == 0) && (size(reduce(Lc, sG)) == 0)));
quit;"""
    o = subprocess.run([S, "-q"], input=sc, capture_output=True, text=True, timeout=int(os.environ.get("DELAI_JOUET", "600"))).stdout.strip()
    res.append(dict(d=list(d), sortie=o)); print(d, o)
Path(os.environ.get("SORTIE_JOUET", "resultats_jouet_theoreme_R.json")).write_text(json.dumps(res, indent=1))
