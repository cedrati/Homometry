#!/usr/bin/env python3
"""[Calc] (1) Histogrammes de multiplicité des distances positives des 6 représentants, et contrôle N = ∏ m_d!.
(2) Spécialisations de F1 : pour chaque rapport spécial admissible t = c/u (liste de speciaux_F1.py), profil de
multiplicités, nombre de matchings ∏ m_d!, et lattice de ker M_sigma pour CHAQUE sigma réalisé : on classe
  'F1'    : L_sigma = réseau de F1 <1_A,1_B,U,C> (indice 1),
  'sous'  : L_sigma ⊂ Q-span de F1 (rang 3 : appariement qui n'existe qu'à ce rapport, rigide dans la famille),
  'NOUVEAU': L_sigma ⊄ Q-span(F1) -> une autre famille passerait par ce point (réfuterait l'isolement de F1)."""
import itertools, math, sys, cypari2
from fractions import Fraction as Fr
from collections import Counter, defaultdict
sys.path.insert(0, '.')
pari = cypari2.Pari()
def hist(S):
    return Counter(b - a for a, b in itertools.combinations(sorted(S), 2))
def nmatch(h): return math.prod(math.factorial(m) for m in h.values())
F1 = lambda u, c: ([0, u, 3*u, 6*u, c, c+u, c+5*u], [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u])
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
print("== (1) Histogrammes (distance: multiplicité, seules les multiplicités >= 2 listées) ==")
for name, (A, B) in [("F1(1,13)", F1(1, 13))] + [("spor%d" % (i+1), p) for i, p in enumerate(SPO)]:
    hA, hB = hist(A), hist(B); assert hA == hB
    rep = {d: m for d, m in sorted(hA.items()) if m >= 2}
    prof = Counter(hA.values())
    print(f"{name:9s} profil {dict(sorted(prof.items()))}  répétées {rep}  N = ∏ m! = {nmatch(hA)}")
# (2) spécialisations
def matchings(A, B):
    # v2 : clés = |différence| avec signe mémorisé (v1 utilisait la différence signée : faux dès que les étiquettes
    # ne sont pas dans l'ordre croissant, cas t < 0 ; lignes manquantes -> noyaux trop gros)
    dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(7), 2):
        d = A[j]-A[i]; dA[abs(d)].append((i, j, 1 if d > 0 else -1))
        d = B[j]-B[i]; dB[abs(d)].append((i, j, 1 if d > 0 else -1))
    keys = sorted(dA); assert sorted(dB) == keys and all(len(dA[d]) == len(dB[d]) for d in keys)
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in keys]):
        rows = []
        for d, pb in zip(keys, perms):
            for (i, j, sa), (k, l, sb) in zip(dA[d], pb):
                e = sa*sb   # a_j - a_i = e (b_l - b_k)
                r = [0]*14; r[j] += 1; r[i] -= 1; r[7+l] -= e; r[7+k] += e; rows.append(r)
        assert len(rows) == 21
        yield rows
def kerint(rows):
    Kp = pari.matkerint(pari.matrix(len(rows), 14, [x for r in rows for x in r]))
    return Kp, int(pari.matsize(Kp)[1])
# rapports spéciaux admissibles : on reprend la construction de speciaux_F1.py (R ∪ R'), sans la relancer en entier
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
cand = set()
for k in KX:
    for m in KI + (0,): cand |= {Fr(m - k), Fr(-m - k)}
for k, k2 in itertools.combinations_with_replacement(KX, 2): cand.add(Fr(-(k + k2), 2))
def canonZ(S):
    return min(tuple(x - min(s*y for y in S) for x in sorted(s*y for y in S)) for s in (1, -1))
print("\n== (2) Spécialisations de F1 (rapports t = c/u de R', u = dénominateur) ==")
tot_new = 0
for t in sorted(cand):
    u, c = t.denominator, t.numerator
    A, B = F1(u, c)
    if len(set(A)) != 7 or len(set(B)) != 7 or canonZ(A) == canonZ(B): continue
    # étiquettes : ordre (0,u,3u,6u,c,c+u,c+5u) / (0,3u,5u,6u,c,c+4u,c+5u) -> U, C dans cet ordre
    U = [0,1,3,6,0,1,5, 0,3,5,6,0,4,5]; C = [0,0,0,0,1,1,1, 0,0,0,0,1,1,1]
    E = pari.matrix(14, 4, [v[i] for i in range(14) for v in ([1]*7+[0]*7, [0]*7+[1]*7, U, C)])
    h = hist(A); N = nmatch(h)
    if N > 300000: print(f"t = {t}: N = {N} trop grand, sauté"); continue
    cl = Counter()
    for rows in matchings(A, B):
        Kp, r = kerint(rows)
        if int(pari.matrank(pari.concat(E, Kp))) > 4: cl["NOUVEAU r=%d" % r] += 1
        elif r == 4: cl["F1 indice %s" % abs(pari.matdet(pari.matinverseimage(Kp, E)))] += 1
        else: cl["sous r=%d" % r] += 1
    tot_new += sum(v for k, v in cl.items() if k.startswith("NOUVEAU"))
    print(f"t = {str(t):6s} profil {dict(sorted(Counter(h.values()).items()))}  N = {N:6d}  {dict(cl)}")
print("TOTAL appariements 'NOUVEAU' :", tot_new)
