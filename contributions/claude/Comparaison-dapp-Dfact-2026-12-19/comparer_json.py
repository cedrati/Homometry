#!/usr/bin/env python3
"""Compare deux sorties JSON en ignorant les champs de temps (clés commençant par 'temps'). Code 0 si identiques."""
import json, sys
def nettoie(o):
    if isinstance(o, dict): return {k: nettoie(v) for k, v in o.items() if not k.startswith("temps")}
    if isinstance(o, list): return [nettoie(v) for v in o]
    return o
a, b = (nettoie(json.load(open(p))) for p in sys.argv[1:3])
print(("IDENTIQUE  " if a == b else "DIFFÉRENT  ") + sys.argv[2]); sys.exit(0 if a == b else 1)
