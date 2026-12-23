#!/usr/bin/env python3
"""Second moteur d'irréductibilité (PARI, polisirreducible) pour TOUS les facteurs de la campagne, et analyse du
seul échec du certificat « degrés mod p » : x^9 - x^6 + 1 = T(x^3) et x^9 - x^3 + 1 = T*(x^3).
Raison attendue : le groupe de Galois de T(x^3) est imprimitif (blocs = racines cubiques d'une même racine de T) ;
le certificat par degrés peut échouer sans que le polynôme soit réductible. Contrôle par Capelli :
T(x^3) irréductible <=> T irréductible et la racine θ de T n'est pas un cube dans Q(θ) (n = 3 impair)."""
import json, cypari2
pari = cypari2.Pari()
res = json.load(open("sortie_campagne.json"))
tous = {}
for r in res:
    for f, e, ok, used in r["facteurs"]: tous[f] = ok
n_ok = 0
for f, ok in sorted(tous.items(), key=lambda t: len(t[0])):
    irr = int(pari.polisirreducible(pari(f.replace("**", "^"))))
    n_ok += irr
    if not ok or not irr: print(f"facteur {f} : certificat degrés mod p = {ok} ; PARI polisirreducible = {irr}")
print(f"facteurs distincts : {len(tous)} ; irréductibles selon PARI : {n_ok}")
# Capelli pour T(x^3) : θ racine de T = y^3 - y^2 + 1 ; θ est-il un cube dans K = Q(θ) ?
K = pari.nfinit("y^3 - y^2 + 1")
fa = pari.nffactor(K, "x^3 - y")
print("Capelli : factorisation de x^3 - θ sur Q(θ) :", fa[0])
print("  -> nombre de facteurs :", int(pari.matsize(fa)[0]), "(1 = θ n'est pas un cube, donc T(x^3) irréductible)")
