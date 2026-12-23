#!/usr/bin/env python3
"""[Calc] Procédure du Lemme 2 (version corrigée, sans cônes) testée sur F1 et les 5 sporadiques.
Pour chaque appariement sigma réalisé par la paire (A,B) :
  L_sigma = ker M_sigma ∩ Z^14, base entière SATURÉE K (matkerint de PARI), rang r.
  Toute paire réalisant sigma s'écrit (A,B) = K t, t ∈ Z^r.  Conditions d'admissibilité = complément d'une réunion
  FINIE de sous-espaces : collisions (a_i = a_j, b_i = b_j) et trivialité (B = eps*pi(A) + s, pi ∈ S_7, eps = ±1).
  On teste : (1) aucune de ces conditions n'est identiquement vraie (famille non vide, générique admissible) ;
             (2) L_sigma ⊗ Q coïncide avec l'espace attendu : <1_A, 1_B, X> pour un sporadique X=(A,B) (r=3),
                 <1_A, 1_B, U, C> pour F1 (r=4), U,C = coefficients de u et c ;
             (3) indice de réseau : L_sigma = Z-span exact de ces vecteurs (pas seulement Q-span)."""
import itertools, cypari2
from collections import defaultdict
pari = cypari2.Pari()
K7 = 7
def matchings(A, B):
    dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(K7), 2):
        dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    keys = sorted(dA)
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in keys]):
        rows = []
        for d, pb in zip(keys, perms):
            for (i, j), (k, l) in zip(dA[d], pb):
                r = [0]*14; r[j] += 1; r[i] -= 1; r[7+l] -= 1; r[7+k] += 1; rows.append(r)
        yield rows
def kerint(rows):
    M = pari.matrix(len(rows), 14, [x for r in rows for x in r])
    Kp = pari.matkerint(M)
    r = int(pari.matsize(Kp)[1])
    return [[int(Kp[i, j]) for j in range(r)] for i in range(14)]
PERMS = list(itertools.permutations(range(K7)))
def admissible(K):
    r = len(K[0])
    zero = lambda v: all(x == 0 for x in v)
    sub = lambda u, v: [a-b for a, b in zip(u, v)]
    for X in (range(0, 7), range(7, 14)):
        for i, j in itertools.combinations(X, 2):
            if zero(sub(K[i], K[j])): return "collision identique %d=%d" % (i, j)
    A = K[:7]; B = K[7:]
    for eps in (1, -1):
        for pi in PERMS:
            D = [[b - eps*a for a, b in zip(A[pi[i]], B[i])] for i in range(7)]
            if all(D[i] == D[0] for i in range(7)): return "triviale identique (eps=%d, pi=%s)" % (eps, pi)
    return "OK"
def compare(K, expected):
    """Q-span égal ? et indice du Z-span de 'expected' dans L = Z-span(K) (1 = égalité exacte)."""
    r = len(K[0])
    MK = pari.matrix(14, r, [x for row in K for x in row])
    E = pari.matrix(14, len(expected), [expected[j][i] for i in range(14) for j in range(len(expected))])
    if int(pari.matrank(E)) != r or int(pari.matrank(pari.concat(MK, E))) != r: return "Q-span différent"
    # coordonnées de E dans la base K (entières car L saturé et E ⊂ L) ; indice = |det|
    sol = pari.matinverseimage(MK, E)
    return "indice [L : <attendu>] = %s" % abs(pari.matdet(sol))
F1 = lambda u, c: ([0, u, 3*u, 6*u, c, c+u, c+5*u], [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u])
SPO = [([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
       ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
one_A = [1]*7 + [0]*7; one_B = [0]*7 + [1]*7
def run(name, A, B, expected_fn):
    stats = defaultdict(int); maxr = 0
    for rows in matchings(A, B):
        K = kerint(rows); r = len(K[0]); maxr = max(maxr, r)
        ad = admissible(K)
        cmp = compare(K, expected_fn(r)) if ad == "OK" else "-"
        stats[(r, ad.split(" (")[0], cmp)] += 1
    print(name)
    for k, v in sorted(stats.items()): print("   r=%d  %-28s %-30s  x%d" % (k[0], k[1], k[2], v))
# F1 : coordonnées de A,B triées par valeur pour (u,c)=(1,13) ; vecteurs U, C dans le MÊME ordre d'étiquettes
u0, c0 = 1, 13
A, B = F1(u0, c0)
U = [0,1,3,6,0,1,5] + [0,3,5,6,0,4,5]; C = [0,0,0,0,1,1,1] + [0,0,0,0,1,1,1]
run("F1 (u,c)=(1,13)", A, B, lambda r: [one_A, one_B, U, C])
for A, B in SPO:
    run("sporadique %s" % A, A, B, lambda r, A=A, B=B: [one_A, one_B, list(A) + list(B)])
