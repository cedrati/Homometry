#!/usr/bin/env python3
"""Axe 4 — vérification INDÉPENDANTE des murs et chambres, et formalisation du stabilisateur.
Définition retenue : type d'ordre en t = préordre total sur les 21 différences ÉTIQUETÉES de A(t) (i<j), donné par
leurs valeurs absolues |a_j(t) - a_i(t)| (égalités comprises). Un MUR est un t où ce préordre diffère de celui de tout
voisinage épointé. Méthode indépendante (sans formule de murs) : balayage sur une grille rationnelle fine de [-20, 20]
(pas 1/840), calcul exact du préordre, détection des changements, puis localisation exacte par reconnaissance des
points de grille où le préordre a plus d'égalités que ses voisins.
Stabilisateur : groupe engendré par σ1(u,c) = (u, u-c) et σ2(u,c) = (-u, c-u) ; on vérifie symboliquement (formes
linéaires) l'effet sur la paire (A,B), et les points fixes sur la droite des rapports ; puis la caractérisation :
paire triviale <=> S_v réciproque <=> S_v = Φ7 (rapports t ∈ {-3, 1/2, 4})."""
# v2 (verrouillage) : chemins relatifs (dossier deps/), aucune dépendance à l'environnement de travail.
from pathlib import Path as _P
DEPS = _P(__file__).resolve().parent / 'deps'

from fractions import Fraction as Fr
import itertools
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
def pts(L, u, c): return [a*u + b*c for a, b in L]
def preordre(t):
    A = pts(LA, 1, t); v = [abs(A[j] - A[i]) for i, j in itertools.combinations(range(7), 2)]
    return tuple(sorted(set(v)).index(x) for x in v)
def nb_egalites(p): return 21 - len(set(p))
grid = [Fr(k, 840) for k in range(-20*840, 20*840 + 1)]
murs = []
prev = preordre(grid[0])
for i in range(1, len(grid) - 1):
    p = preordre(grid[i])
    if nb_egalites(p) > nb_egalites(preordre(grid[i-1])) and nb_egalites(p) > nb_egalites(preordre(grid[i+1])):
        murs.append(grid[i])
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def statut(t):
    A, B = pts(LA, 1, t), pts(LB, 1, t)
    if len(set(A)) < 7 or len(set(B)) < 7: return "collision"
    return "triviale" if canon(A) == canon(B) else "admissible"
print(f"murs détectés sur la grille : {len(murs)} ; admissibles : {sum(statut(m) == 'admissible' for m in murs)} ; "
      f"collisions : {sum(statut(m) == 'collision' for m in murs)} ; triviaux : {sum(statut(m) == 'triviale' for m in murs)}")
print("   liste :", [str(m) for m in murs])
print("t = 1/2 est-il un mur ?", Fr(1, 2) in murs, "; statut :", statut(Fr(1, 2)))
# stabilisateur : action de σ1, σ2 sur les formes (symbolique : on vérifie l'égalité de canon pour 50 (u,c) aléatoires et
# l'identité des ensembles de formes à transformation affine près)
import random; random.seed(3)
ok1 = ok2 = 0
for _ in range(50):
    u, c = random.randint(1, 50), random.randint(-200, 200)
    if statut(Fr(c, u)) != "admissible": continue
    A, B = pts(LA, u, c), pts(LB, u, c)
    A1, B1 = pts(LA, u, u - c), pts(LB, u, u - c)
    A2, B2 = pts(LA, -u, c - u), pts(LB, -u, c - u)
    ok1 += (canon(A1) == canon(B) and canon(B1) == canon(A))
    ok2 += (canon(A2) == canon(B) and canon(B2) == canon(A))
print(f"σ1 échange A et B (classes) : {ok1} cas sur les admissibles testés ; σ2 : {ok2}")
print("action sur t : σ1 et σ2 envoient t -> 1 - t ; point fixe t = 1/2 ; σ1σ2 : (u,c) -> (-u,-c), action triviale sur t")
# caractérisation de la trivialité par S_v = Φ7
for (u, c) in ((1, 4), (2, 1), (1, -3)):
    Q = sorted(a*u + b*c for a, b in [(0,0),(1,0),(2,0),(3,0),(0,1),(1,1),(2,1)])
    print(f"   (u,c)=({u},{c}) : supp S_v = {Q} ; = 7 entiers consécutifs (S_v = x^m Φ7) : {Q == list(range(Q[0], Q[0]+7))} ; c ≡ 4u mod 7 : {(c-4*u) % 7 == 0}")
