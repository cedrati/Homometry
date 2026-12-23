#!/usr/bin/env python3
"""Exécute Singular (moteur indépendant : primdecGTZ, primdecSY, radical, std) sur les 90 scripts singular/*.sing ;
délai maximal 300 s par cas ; le cas long est exclu sauf INCLURE_LONG=1 ; écrit resultats_singular.json. Le chemin de l'exécutable est pris dans $SINGULAR ou détecté."""
import json, os, subprocess, shutil, glob, time
from pathlib import Path
ICI = Path(__file__).resolve().parent
S = os.environ.get("SINGULAR") or shutil.which("Singular") or next(iter(glob.glob("/usr/local/lib/python3*/dist-packages/sage_wheels/bin/Singular") + glob.glob(str(Path.home()) + "/**/sage_wheels/bin/Singular", recursive=True)), None)
assert S, "Singular introuvable"
ver = subprocess.run([S, "-q"], input='print(system("version")); quit;', capture_output=True, text=True).stdout.strip()
res = []
LONG = "k10_0_1_2_3_5_7_8_9_11_14"          # cas long : exclu de la passe par défaut (durée dépendante de la machine), voir REPRODUIRE.sh partie singular_long
for f in sorted((ICI / "singular").glob("*.sing")):
    t = time.time()
    if f.stem == LONG and os.environ.get("INCLURE_LONG") != "1":
        res.append({"cas": f.stem, "exclu_par_defaut": True, "duree_s": 0}); continue
    try:
        out = subprocess.run([S, "-q", str(f)], capture_output=True, text=True, timeout=300).stdout
        d = {"cas": f.stem, "delai_depasse": False}
        for line in out.splitlines():
            if "=" in line and not line.startswith("RESULTAT"):
                k, v = line.split("=", 1); d[k.strip()] = int(v) if v.strip().lstrip("-").isdigit() else v.strip()
    except subprocess.TimeoutExpired:
        d = {"cas": f.stem, "delai_depasse": True}
    d["duree_s"] = round(time.time() - t, 1); res.append(d); print(json.dumps(d, ensure_ascii=False), flush=True)
Path("resultats_singular.json").write_text(json.dumps(dict(version_singular=ver, cas=[{k: v for k, v in d.items() if k != "duree_s"} for d in res]), ensure_ascii=False, indent=1))
