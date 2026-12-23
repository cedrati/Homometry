# Audit independant de la famille A : pour chaque rho de F_p, on construit la configuration et on teste DIRECTEMENT
# (enumeration des evenements) : epinglages requis (instant 0 par Y_1 et Y_k ; c_j par Y_{j+1}, j <= k-2),
# epinglage de c_k par Y_1, de c_{k-1} par Y_k, tau ; on compare a Pi_k(rho) != 0 et a J_a(rho) != 0.
import itertools
from collections import Counter
from epinglage import inv, events, free, pin_structure
def Pi_factors(k, r, p):
    m = k - 2; P = lambda e: pow(r, e, p)
    fs = [r, r - 1, P(m) + 1] + [P(d) - 1 for d in range(1, m + 1)]
    fs += [P(m) - 2 * P(k - 1 - j) + 1 for j in range(2, k - 1)]
    fs += [P(m + a - 1) - P(a - 1) + 2 * P(m + 1) - 2 * P(m) for a in range(2, k)]
    for a in range(2, k):
        for j in range(1, k - 1):
            if j == a - 1: continue
            fs.append(2*P(m+1) - 2*P(m) + P(m+a-1) - P(a-1) + P(j-1) + P(m+j-1) - 2*P(m+j))
            fs.append(2*P(m+1) - 2*P(m) + P(m+a-1) - P(a-1) - P(m+j) - P(j) + 2*P(j-1))
    return [f % p for f in fs]
def J_factors(k, r, p):
    m = k - 2; return [(2 * pow(r, m + 1, p) - pow(r, m, p) - pow(r, a - 1, p)) % p for a in range(2, k - 1)]
def config(k, r, p):
    m = k - 2; C = pow(r, m, p); Dl = (C - 1) % p
    s1 = (1 + C) * inv(1 - C, p) % p; s = r * inv(r - 1, p) % p; sig = (-2 * inv(Dl, p)) % p
    c = {j: pow(r, j - 1, p) * Dl * inv(2 * C, p) % p for j in range(1, k)}; c[k] = Dl * inv(C + 1, p) % p
    Y = [(s1, 1)] + [(s, (-s * c[a - 1]) % p) for a in range(2, k)] + [(sig, 1)]
    return Y, c
c = Counter()
for p in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
    for k in (3, 4, 5, 6):
        for r in range(2, p):
            m = k - 2; C = pow(r, m, p)
            if C in (0, 1, p - 1): continue
            Pi_ok = all(f != 0 for f in Pi_factors(k, r, p)); J_ok = all(f != 0 for f in J_factors(k, r, p))
            Y, cc = config(k, r, p)
            if len(set(Y)) < k: c[("lignes confondues", Pi_ok)] += 1; continue
            V = {0}; X = (1, 0); ev = events(V, Y, p)
            def pinned(t, who): return t in ev and all(any(("Y", i) in pr for i in who) and all(("Y", i) in pr for i in who) for pr in ev[t])
            req = pinned(0, {0, k - 1}) and all(pinned(cc[j], {j}) for j in range(1, k - 1)) and free(V, Y, X, p)
            ck = pinned(cc[k], {0}); ck1 = pinned(cc[k - 1], {k - 1})
            if Pi_ok:
                c["Pi != 0"] += 1
                c["Pi != 0 => epinglages requis + X libre"] += req
                c["Pi != 0 => Y_1 epingle c_k"] += ck
                c[("Pi != 0 : Y_k epingle c_{k-1}", ck1, "J != 0", J_ok)] += 1
                _, _, _, A1, A2, _, tau, _, _ = pin_structure(V, Y, p)
                c[("Pi != 0 : tau", tau)] += 1
            else:
                c[("Pi = 0", "epinglages requis quand meme" if req else "echec")] += 1
for k, v in sorted(c.items(), key=str): print(k, v)
