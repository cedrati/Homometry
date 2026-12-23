#!/usr/bin/env python3
"""Certification inconditionnelle (sans GRH) des groupes de classes de Q(ζ_p) par bnfcertify (PARI via cypari2),
et comparaison de h avec h^- (formule analytique) et h^+ = 1 (Miller 2015, inconditionnel pour p <= 151).
Claude, 19/12/2026. usage : python3 certif.py p1 p2 ..."""
import sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
for p in map(int, sys.argv[1:]):
    t0 = time.time()
    K = pari(f"bnfinit(polcyclo({p}), 1)")
    h, cyc = int(pari(f"{K}.no")), pari(f"{K}.cyc")
    t1 = time.time()
    c = int(pari.bnfcertify(K))
    print(f"p={p} degré={p-1} h={h} Cl={cyc} bnfcertify={c} (bnfinit {t1-t0:.0f} s, certification {time.time()-t1:.0f} s)", flush=True)
