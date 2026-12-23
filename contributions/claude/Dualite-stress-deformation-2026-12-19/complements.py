#!/usr/bin/env python3
"""Dualité coupes / cycles dans Q^L — calcul exact des espaces du RAPPORT §3 et test des relations candidates.
Notations : R = diag(R_A, R_B) : Q^14 -> Q^42 (différences sur les arêtes) ; C = Im R (coupes, dim 12) ; Z = C^⊥ (cycles, dim 30) ;
Π = (π_A ; π_B) : Q^L -> Q^42, g -> (g∘len_A, g∘len_B) ; J = diag(1,-1) ; X = ker(Π^T J) ⊂ Q^42 (sommes par classe égales).
  W = W_commun = {g : Πg ∈ Z} = (Π^T C)^⊥        U = {h : Πh ∈ C} = (Π^T Z)^⊥       (⊥ : produit scalaire standard de Q^L)
Relations [D] (rapport) : W ∩ U = 0 ; Σ_ℓ m_ℓ g_ℓ h_ℓ = 0 (g∈W, h∈U) ; dim(X∩C) = 12-|L|+c ; dim(X∩Z) = 30-|L|+u.
Relations testées [Calc] : X∩C = Π(U) (⇔ ker Φ = K_∩) ; dim Γ_+ = dim(X∩Z) ; u = d_fact ; c - u = |L| - 12."""
import json, itertools, sys
from fractions import Fraction as Fr
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
src = (ICI / "dualite.py").read_text().rsplit('if __name__ == "__main__":', 1)[0]
exec(src)
def graphe_transport_plus(A, B):
    """dim Γ_+ = dim Σ_σ {(w, P_σ w) : w ∈ ker M_σ^T} (moteur indépendant de celui de la PR #39 : bases via ker())"""
    dA, dB = {}, {}
    for i, j in itertools.combinations(range(7), 2): dA.setdefault(A[j]-A[i], []).append((i, j)); dB.setdefault(B[j]-B[i], []).append((i, j))
    cles = sorted(dA); EA = [e for d in cles for e in dA[d]]; EB = [e for d in cles for e in dB[d]]
    iA = {e: n for n, e in enumerate(EA)}; iB = {e: n for n, e in enumerate(EB)}; somme = []
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in cles]):
        sig = {}
        for d, pb in zip(cles, perms):
            for ea, eb in zip(dA[d], pb): sig[iA[ea]] = iB[eb]
        Mt = [[0]*21 for _ in range(14)]
        for (i, j), a in iA.items():
            kk, l = EB[sig[a]]; Mt[j][a] += 1; Mt[i][a] -= 1; Mt[7+l][a] -= 1; Mt[7+kk][a] += 1
        for w in ker(Mt, 21):
            y = [Fr(0)]*21
            for a in range(21): y[sig[a]] = w[a]
            somme.append(w + y)
        somme = [list(r) for r in rref(somme, 42)[0]]
    return len(somme)
def etude(A, B, avec_gamma):
    L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: n for n, l in enumerate(L)}; nL = len(L)
    EA = list(itertools.combinations(range(7), 2))
    m = Counter(b - a for a, b in itertools.combinations(A, 2))
    # R (42 x 14) ; colonnes de R = base de C ; Z = ker R^T
    R = []
    for (i, j) in EA: r = [0]*14; r[j] = 1; r[i] = -1; R.append(r)
    for (i, j) in EA: r = [0]*14; r[7+j] = 1; r[7+i] = -1; R.append(r)
    Cbase = [[R[e][c] for e in range(42)] for c in range(14)]
    Zbase = ker(Cbase, 42)
    Pi = [[int(A[j]-A[i] == l) for l in L] for (i, j) in EA] + [[int(B[j]-B[i] == l) for l in L] for (i, j) in EA]   # 42 x |L|
    PiT = [list(r) for r in zip(*Pi)]
    def PiT_de(v): return [sum(PiT[l][e]*v[e] for e in range(42)) for l in range(nL)]
    W = ker([PiT_de(v) for v in Cbase], nL)          # (Π^T C)^⊥
    U = ker([PiT_de(v) for v in Zbase], nL)          # (Π^T Z)^⊥
    c, u = len(W), len(U)
    WU = rg(W + U, nL) == c + u
    orth_m = all(sum(m[L[l]]*g[l]*h[l] for l in range(nL)) == 0 for g in W for h in U)
    # X = ker(Π^T J)
    PiTJ = [[PiT[l][e] * (1 if e < 21 else -1) for e in range(42)] for l in range(nL)]
    X = ker(PiTJ, 42)
    XC = inter(X, Cbase, 42); XZ = inter(X, Zbase, 42)
    PiU = [[sum(Pi[e][l]*h[l] for l in range(nL)) for e in range(42)] for h in U]
    PiW = [[sum(Pi[e][l]*g[l] for l in range(nL)) for e in range(42)] for g in W]
    res = dict(A=A, B=B, nb_longueurs=nL, c=c, u=u, W_inter_U_nul=WU, W_orth_U_pour_m=orth_m,
               dim_X=len(X), dim_X_inter_C=len(XC), dim_X_inter_Z=len(XZ),
               index_coupes=(len(XC) == 12 - nL + c), index_cycles=(len(XZ) == 30 - nL + u),
               X_inter_C_egal_Pi_U=egal(XC, PiU, 42) if XC else (u == 0),
               Pi_W_dans_X_inter_Z=inclus(PiW, XZ, 42) if PiW else True)
    if avec_gamma: g = graphe_transport_plus(A, B); res["dim_Gamma_plus"] = g; res["Gamma_plus_egal_dim_X_inter_Z"] = (g == len(XZ))
    return res
if __name__ == "__main__":
    nom = sys.argv[1]; dual = json.load(open(ICI / f"resultats_dualite_{nom}.json")); out = []
    for r in dual:
        e = etude(r["A"], r["B"], True); e["indice1"] = r["indice1"]
        e["D_fact"] = max(ch["d_fact"] for ch in r["choix"]); e["u_egal_D_fact"] = (e["u"] == e["D_fact"]); e["c_moins_u_egal_L_moins_12"] = (e["c"] - e["u"] == e["nb_longueurs"] - 12)
        out.append(e); print(json.dumps(e, ensure_ascii=False), flush=True)
    Path(f"resultats_complements_{nom}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    cles = [k for k, v in out[0].items() if isinstance(v, bool)]
    print("BILAN", nom, {k: sum(o[k] for o in out) for k in cles}, "/", len(out))
