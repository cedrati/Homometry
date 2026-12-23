#!/usr/bin/env python3
"""[Calc] Post-traitement de balayage_k6.c : classes de paires homométriques non triviales modulo multiplicateurs,
puis test EXACT de relèvement (tous les appariements admissibles, noyau entier ET forme de Smith) sur chaque classe.
Le relèvement est invariant par multiplicateur commun (le critère est F_p-linéaire), donc un représentant suffit.
usage : python3 post_balayage.py p fichier"""
import sys, itertools
p = int(sys.argv[1]); fichier = sys.argv[2]
KK = sys.argv[3] if len(sys.argv) > 3 else "6"; sys.argv = [sys.argv[0], str(p), KK]
import releve_exact as R
def mclass(A, B):
    best = None
    for m in range(1, p):
        a, b = R.canon([m*x % p for x in A]), R.canon([m*x % p for x in B])
        c = tuple(sorted((a, b)))
        if best is None or c < best: best = c
    return best
classes = set()
for line in open(fichier):
    g = " ".join(line.split()[1:]).split(";")
    forms = [tuple(int(v) for v in s.split()) for s in g]
    for A, B in itertools.combinations(forms, 2): classes.add(mclass(A, B))
nrel = nnon = ndes = nchute_rel = 0; ex = []; nsig_max = 0
for A, B in sorted(classes):
    x = list(A) + list(B); ok = False; nsig = 0
    chute = False
    if R.lift_hist(A, B):                      # certificat explicite rapide (relèvement exhibé)
        nrel += 1; continue
    for rows in R.matchings(A, B):
        nsig += 1
        okK, okS, rq, rp = R.test_sigma(rows, x)
        if okK != okS: ndes += 1
        if rp < rq: chute = True
        if okK: ok = True; break
        if nsig >= 200000: break
    if ok and chute: nchute_rel += 1
    nsig_max = max(nsig_max, nsig)
    if ok: nrel += 1
    else:
        nnon += 1; ex.append((A, B, nsig))
        assert nsig < 200000, 'troncature : test incomplet'
print(f"p={p} : classes (mod multiplicateurs) de paires non triviales = {len(classes)} ; relevables = {nrel} ; "
      f"NON relevables (tous σ) = {nnon} ; désaccords K/S = {ndes} ; relevables malgré une chute de rang pour un σ = {nchute_rel}")
for e in ex: print("   non relevable :", e[0], e[1], "#σ testés =", e[2])
