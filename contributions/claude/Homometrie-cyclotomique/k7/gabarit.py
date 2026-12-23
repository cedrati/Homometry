#!/usr/bin/env python3
"""[Calc] Famille à deux paramètres F1 (Rosenblatt–Seymour avec le trinôme 1 - x^2 + x^3) :
 A(u,c) = u·{0,1,3,6} ∪ (c + u·{0,1,5}),  B(u,c) = u·{0,3,5,6} ∪ (c + u·{0,4,5})
(A = T·S, B = T*·S avec T = 1 - x^2 + x^3, T* = 1 - x + x^3, S = 1+x+x^2+x^3 + x^c(1+x+x^2), dilatés par u).
Compte les paires (G-orbites non ordonnées) non triviales distinctes obtenues dans Z/p, comparé à (p-1)(p-3)/4."""
import sys
def canon(A, p):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
X, Y, X2, Y2 = (0,1,3,6), (0,1,5), (0,3,5,6), (0,4,5)
for p in (map(int, sys.argv[1:]) if __name__ == "__main__" else []):
    S = set()
    for u in range(1, p):
        for c in range(p):
            A = {(u*x) % p for x in X} | {(c + u*y) % p for y in Y}
            B = {(u*x) % p for x in X2} | {(c + u*y) % p for y in Y2}
            if len(A) != 7 or len(B) != 7: continue
            a, b = canon(A, p), canon(B, p)
            if a == b: continue
            S.add(tuple(sorted((a, b))))
    print(f"p={p} : paires de la famille F1 = {len(S)} ; (p-1)(p-3)/4 = {(p-1)*(p-3)//4}")
