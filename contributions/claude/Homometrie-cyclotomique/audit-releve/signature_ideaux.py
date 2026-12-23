#!/usr/bin/env python3
"""[Calc] Signature arithmétique d'une paire homométrique (A, B) de Z/p dans Z[ζ_p] :
factorisation des idéaux (a) et (b), a = Σ_{x∈A} ζ^x. Pour chaque premier ℓ, on fixe P0 au-dessus de ℓ et on écrit
chaque facteur comme σ_j(P0), σ_j : ζ ↦ ζ^j, j ∈ (Z/p)^× modulo le groupe de décomposition <ℓ>.
Claude, 18/12/2026. usage : appelé par les autres scripts."""
import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9)
_K = {}
def K_of(p):
    if p not in _K: _K[p] = pari(f"nfinit(polcyclo({p}, t))")
    return _K[p]
def elt(S): return pari("+".join(f"t^{x}" for x in S))
def signature(p, S):
    K = K_of(p); F = pari.idealfactor(K, elt(S)); out = []
    for i in range(int(pari(f"#{F}[,1]"))):
        P = F[0][i]; e = int(F[1][i]); l = int(P[0]); f = int(P[3])
        P0 = pari.idealprimedec(K, l)[0]
        # groupe de décomposition D = <l mod p>
        D = sorted({pow(l, i, p) for i in range(p)} - {0})
        js = []
        for j in range(1, p):
            Q = pari.nfgaloisapply(K, pari(f"Mod(t^{j}, polcyclo({p}, t))").lift(), P0)
            if pari.idealhnf(K, Q) == pari.idealhnf(K, P): js.append(j)
        out.append((l, f, e, min(js), D))
    return sorted(out)
def fmt(sig):
    from collections import defaultdict
    g = defaultdict(list)
    for (l, f, e, j, D) in sig: g[(l, f)].append((j, e))
    return " · ".join(f"{l}{'' if f == 1 else f'(deg {f})'}:[" + ",".join(f"σ{j}" + (f"^{e}" if e > 1 else "") for j, e in sorted(v)) + "]" for (l, f), v in sorted(g.items()))
if __name__ == "__main__":
    for (p, A, B, nom) in [(13, (0,1,4,6), (0,2,3,7), "k=4, paire sporadique de Rosenblatt (mod 13)")]:
        print(nom); print("   (a) :", fmt(signature(p, A))); print("   (b) :", fmt(signature(p, B)))
