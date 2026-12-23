#!/usr/bin/env python3
"""Reproduction indépendante et extension aux 109 fibres de la construction symétrique de ChatGPT (PR #37, 8e1007b) :
Γ_σ = {(w, P_σ w) : w ∈ W_σ} ⊂ Q^{E(A)} ⊕ Q^{E(B)},  Γ_∩ = ∩ Γ_σ,  Γ_+ = Σ Γ_σ.
Proposition [D] (voir RAPPORT) : Γ_∩ = {(g∘len_A, g∘len_B) : g ∈ W_commun intrinsèque}, donc dim Γ_∩ = dim W_commun.
Contrôles : dim Γ_∩ calculée directement (noyau des contraintes empilées) ; dim Γ_+ dans les deux orientations."""
import json, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "cycles_communs.py").read_text().split('if __name__ == "__main__":')[0])
def noyau(rows, n):
    R, piv = rref(rows, n); B = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        B.append(v)
    return B
def gammas(A, B):
    k = 7; dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2): dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    cles = sorted(dA); EA = [e for d in cles for e in dA[d]]; EB = [e for d in cles for e in dB[d]]
    iA = {e: n for n, e in enumerate(EA)}; iB = {e: n for n, e in enumerate(EB)}
    somme = []; contraintes = []
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        sig = {}
        for d, pb in zip(cles, perms):
            for ea, eb in zip(dA[d], pb): sig[iA[ea]] = iB[eb]
        Mt = [[0]*21 for _ in range(2*k)]
        for (i, j), a in iA.items():
            kk, l = EB[sig[a]]; Mt[j][a] += 1; Mt[i][a] -= 1; Mt[k+l][a] -= 1; Mt[k+kk][a] += 1
        for w in noyau(Mt, 21):
            y = [Fr(0)]*21
            for a in range(21): y[sig[a]] = w[a]
            somme.append(w + y)
        # Γ_σ = {(x,y) : M_σ^T x = 0, y = P_σ x}  -> contraintes linéaires sur Q^42
        for r in Mt: contraintes.append([Fr(v) for v in r] + [Fr(0)]*21)
        for a in range(21):
            c = [Fr(0)]*42; c[a] = Fr(1); c[21 + sig[a]] = Fr(-1); contraintes.append(c)
    return 42 - len(rref(contraintes, 42)[0]), len(rref(somme, 42)[0])
if __name__ == "__main__":
    r = json.load(open(ICI / "resultats_cycles_communs_109.json")); out = []
    for x in r:
        ci, sp = gammas(x["A"], x["B"]); ci2, sp2 = gammas(x["B"], x["A"])
        out.append(dict(indice1=x["indice1"], A=x["A"], B=x["B"], dim_W_commun=x["dim_commun_direct"], dim_Gamma_inter=(ci, ci2), dim_Gamma_plus=(sp, sp2)))
        print(x["indice1"], "dimW_commun", x["dim_commun_direct"], "Γ∩ (A,B),(B,A)", ci, ci2, "Γ+", sp, sp2, flush=True)
    Path("resultats_graphes_transport_109.json").write_text(json.dumps(out, indent=1))
    print("Γ∩ = W_commun (deux orientations) :", sum(o["dim_Gamma_inter"] == (o["dim_W_commun"],)*2 for o in out), "/", len(out))
    print("Γ+ symétrique :", sum(o["dim_Gamma_plus"][0] == o["dim_Gamma_plus"][1] for o in out), "/", len(out))
