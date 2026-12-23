# Point precis 2 : chercher des supports minimaux avec tau >= 2 (seul cas ou r <= ell'+1 n'est pas demontre),
# par construction dirigee : n = 1 ou 2, paires d'actifs se croisant hors de V a des instants de contact de X.
# Graine fixe. On teste r <= ell'+1 sur chaque cas tau >= 2 rencontre.
import random, itertools
from collections import Counter
from epinglage import *
rng = random.Random(20261217); c = Counter(); worst = None; ex = None
def line_through(t, x, w, p): return (w % p, (x - w * t) % p)
for trial in range(60000):
    p = rng.choice([11, 13, 17]); n = rng.choice([1, 2]); V = set(rng.sample(range(p), n))
    w0 = rng.randrange(1, p); a0 = rng.randrange(p); X = (w0, a0)
    # contacts cibles : visites de X ; on fait croiser des paires aux instants de visite de X, hors de V
    M = []
    targets = [((v - a0) * inv(w0, p)) % p for v in V]
    npairs = rng.randint(2, 3)
    for _ in range(npairs):
        t = rng.choice(targets + [rng.randrange(p)])
        x = rng.randrange(p)
        if x in V: continue
        for _ in range(2):
            M.append(line_through(t, x, rng.randrange(1, p), p))
        # le croisement de X avec le dernier actif devient une nouvelle cible
        wY, aY = M[-1]
        if wY != w0: targets.append(((aY - a0) * inv(w0 - wY, p)) % p)
    M = list(dict.fromkeys(m for m in M if m != X))
    if len(M) < 4: continue
    T = T_of(V, M, p)
    if not T or len(T) > p - 2: continue
    # completer pour rendre X libre : ajouter des actifs qui visitent V aux instants manquants
    H = set(events(V, M + [X], p)) - T
    for t in H:
        v = rng.choice(sorted(V)); M.append(line_through(t, v, rng.randrange(1, p), p))
    M = list(dict.fromkeys(m for m in M if m != X))
    if len(M) > 9: continue
    T = T_of(V, M, p)
    if not T or len(T) > p - 2 or not free(V, M, X, p): continue
    A = minimal_support(V, M, X, p)
    if not A: continue
    pins, P1, Q, A1, A2, edges, tau, D, ev = pin_structure(V, A, p)
    ell = len(ev) - n; r = len(A); c["supports minimaux"] += 1; c[("tau", tau)] += 1
    if tau >= 2:
        g = r - (ell + 1)
        c["tau>=2 : r <= ell+1"] += (g <= 0)
        if worst is None or g > worst[0]: worst = (g, p, sorted(V), A, X, sorted(ev), tau)
print(dict(c)); print("pire ecart r - (ell+1) parmi tau >= 2 :", worst)
