#!/usr/bin/env python3
"""L1–L4 : espace de déformation factorielle E(F,G), application Θ vers les positions, comparaison aux réseaux L_sigma.
MOTEUR INDÉPENDANT : arithmétique entière/rationnelle Python pure (fractions), aucun appel à SymPy/PARI/Sage.
Entrée : sortie_campagne.json (PR #27) pour les listes de facteurs (chaînes), relues par un évaluateur polynomial maison ;
le produit des facteurs est revérifié égal à H_A.
Pour chaque instance et CHAQUE choix admissible de facteur retourné F = f · R (f irréductible non réciproque divisant
P_A, R produit d'une sous-famille des facteurs réciproques de P_A), on calcule :
  dim E, dim ker Θ|_E, dim Im Θ, d_fact_ancien = dim E - 2, d_fact = dim Im Θ - 1,
  1_A+1_B ∈ Im Θ ?, 1_A-1_B ∈ Im Θ ?,
  d_app = max_sigma dim ker M_sigma - 2 (étiquettes croissantes), inclusion Im Θ ⊂ ker M_sigma (pour quels sigma),
  égalité Im Θ + <1_A,1_B> = ker M_sigma pour un sigma de dimension maximale."""
import json, sys, itertools, hashlib
from fractions import Fraction as Fr
from collections import defaultdict
from math import gcd
class Pol:
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v}
    @staticmethod
    def c(v): return v if isinstance(v, Pol) else Pol({0: v})
    def __add__(s, o): o = Pol.c(o); d = dict(s.d); [d.__setitem__(k, d.get(k, 0)+v) for k, v in o.d.items()]; return Pol(d)
    __radd__ = __add__
    def __neg__(s): return Pol({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-Pol.c(o))
    def __rsub__(s, o): return Pol.c(o) - s
    def __mul__(s, o):
        o = Pol.c(o); d = defaultdict(int)
        for a, u in s.d.items():
            for b, v in o.d.items(): d[a+b] += u*v
        return Pol(d)
    __rmul__ = __mul__
    def __pow__(s, n):
        r = Pol({0: 1})
        for _ in range(n): r = r*s
        return r
    def __eq__(s, o): return s.d == Pol.c(o).d
    def __hash__(s): return hash(tuple(sorted(s.d.items())))
    def deg(s): return max(s.d)
    def low(s): return min(s.d)
    def rev(s): D = s.deg() + s.low(); return Pol({D-k: v for k, v in s.d.items()})   # réflexion autour du centre
def divmod_exact(N, Dv):
    N = Pol(dict(N.d)); q = {}; dd = Dv.deg(); lc = Dv.d[dd]; lo = Dv.low()
    if lo: return None
    while N.d and N.deg() >= dd:
        k = N.deg() - dd; c = N.d[N.deg()]
        if c % lc: return None
        c //= lc; q[k] = c; N = N - Pol({k: c})*Dv
    return Pol(q) if not N.d else None
X = Pol({1: 1})
def parse(s): return eval(s, {"x": X})
def is_recip(f): r = f.rev(); return r == f or r == -f
# ---------- algèbre linéaire exacte ----------
def rref(rows, n):
    M = [[Fr(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [v/pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: f = M[i][c]; M[i] = [a-f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv
def nullspace(rows, n):
    R, piv = rref(rows, n) if rows else ([], [])
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [Fr(0)]*n; v[f] = Fr(1)
        for row, pc in zip(R, piv): v[pc] = -row[f]
        basis.append(v)
    return basis
def rank(rows, n): return len(rref(rows, n)[0]) if rows else 0
def in_span(v, basis, n): return rank(basis + [v], n) == rank(basis, n)
# ---------- E(F,G) et Θ ----------
def groupes(F, G, refl):
    SF = sorted(F.d); SG = sorted(G.d); g = defaultdict(list)
    for i, s in enumerate(SF):
        e = (SF[0] + SF[-1] - s) if refl else s
        for j, t in enumerate(SG): g[e + t].append((i, j))
    return SF, SG, g
def etude(F, G):
    SF, SG, gA = groupes(F, G, False); _, _, gB = groupes(F, G, True)
    nF, nG = len(SF), len(SG); n = nF + nG; imin, imax = 0, nF - 1
    def vec(i, j, refl):
        v = [0]*n
        if refl: v[imin] += 1; v[imax] += 1; v[i] -= 1
        else: v[i] += 1
        v[nF + j] += 1; return v
    rows = []
    for refl, g in ((False, gA), (True, gB)):
        for e, mem in g.items():
            v0 = vec(*mem[0], refl)
            for m in mem[1:]: rows.append([a-b for a, b in zip(vec(*m, refl), v0)])
    coefA = {e: sum(F.d[SF[i]]*G.d[SG[j]] for i, j in mem) for e, mem in gA.items()}
    coefB = {e: sum(F.d[SF[i]]*G.d[SG[j]] for i, j in mem) for e, mem in gB.items()}
    ptsA = sorted(e for e, c in coefA.items() if c); ptsB = sorted(e for e, c in coefB.items() if c)
    assert all(coefA[e] == 1 for e in ptsA) and all(coefB[e] == 1 for e in ptsB)
    Th = [vec(*gA[e][0], False) for e in ptsA] + [vec(*gB[e][0], True) for e in ptsB]
    E = nullspace(rows, n)
    img = [[sum(Fr(a)*b for a, b in zip(row, v)) for row in Th] for v in E]
    k = len(ptsA)
    return dict(dimE=len(E), rangR=rank(rows, n), dimIm=rank(img, 2*k), dimKer=len(E)-rank(img, 2*k),
                img=img, ptsA=ptsA, ptsB=ptsB, contraintes=len(rows), nF=nF, nG=nG)
# ---------- appariements (étiquettes croissantes, différences positives) ----------
def noyaux_sigma(A, B):
    k = len(A); dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2): dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    keys = sorted(dA); assert all(len(dA[d]) == len(dB[d]) for d in keys)
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in keys]):
        rows = []
        for d, pb in zip(keys, perms):
            for (i, j), (kk, l) in zip(dA[d], pb):
                r = [0]*(2*k); r[j] += 1; r[i] -= 1; r[k+l] -= 1; r[k+kk] += 1; rows.append(r)
        yield rows
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
# ---------- campagne ----------
def instance(r):
    A = sorted(r["A"]); PA = Pol({a: 1 for a in A}); H = PA * PA.rev()
    facs = [(parse(f), e) for f, e, _, _ in r["facteurs"]]
    prod = Pol({0: 1})
    for f, e in facs: prod = prod * f**e
    assert prod == H or prod == -H, "produit des facteurs != H_A"
    # facteurs de P_A (avec multiplicité)
    fa = []; Q = PA
    for f, e in facs:
        while True:
            q = divmod_exact(Q, f)
            if q is None: break
            fa.append(f); Q = q
    assert Q == Pol({0: 1}) or Q == Pol({0: -1})
    nonrec = [f for f in fa if not is_recip(f)]; rec = [f for f in fa if is_recip(f)]
    k = len(A); kA = len(A); B0 = sorted(r["B_attendu"])
    choix = []
    for f in sorted(set(nonrec), key=lambda p: sorted(p.d.items())):   # v2 : ordre déterministe
        for sub in itertools.chain.from_iterable(itertools.combinations(range(len(rec)), m) for m in range(len(rec)+1)):
            F = f
            for i in sub: F = F * rec[i]
            for sg in (1, -1):
                Fs = F * sg; G = divmod_exact(PA, Fs)
                if G is None: continue
                PB = Fs.rev() * G
                if not all(v == 1 for v in PB.d.values()) or len(PB.d) != k: continue
                choix.append((Fs, G, len(sub)))
    # appariements
    noy = []
    for rows in noyaux_sigma(A, B0):
        noy.append(nullspace(rows, 2*k))
    dapp = max(len(N) for N in noy) - 2
    res = []
    one = [Fr(1)]*k + [Fr(0)]*k; oneB = [Fr(0)]*k + [Fr(1)]*k
    for Fs, G, nrec in choix:
        e = etude(Fs, G)
        # aligner : les points obtenus sont A (translaté) et B ou B# ; on compare aux bonnes étiquettes
        pa, pb = e["ptsA"], e["ptsB"]
        Bref = [v - pb[0] for v in pb]; Bc = [v - B0[0] for v in B0]
        img = e["img"]
        if Bref != Bc:  # le partenaire obtenu est le réfléchi de B0 : on retourne les étiquettes de B
            assert canon(Bref) == canon(Bc)
            img = [row[:k] + [-v for v in reversed(row[k:])] for row in img]
            noyaux = []
            for N in noy: noyaux.append(N)
        sumv = [a+b for a, b in zip(one, oneB)]; difv = [a-b for a, b in zip(one, oneB)]
        c_plus = in_span(sumv, img, 2*k); c_moins = in_span(difv, img, 2*k)
        inclus = [i for i, N in enumerate(noy) if all(in_span(v, N, 2*k) for v in img)]
        egal = any(len(noy[i]) == dapp + 2 and rank(img + [one, oneB], 2*k) == len(noy[i]) for i in inclus)
        res.append(dict(F=str(sorted(Fs.d.items()))[:60], nrec_dans_F=nrec, degF=Fs.deg(), dimE=e["dimE"], dimKer=e["dimKer"],
                        dimIm=e["dimIm"], d_fact_ancien=e["dimE"]-2, d_fact=e["dimIm"]-1, un_plus=c_plus, un_moins=c_moins,
                        nb_sigma_contenant=len(inclus), egal_noyau_max=egal, B_reflechi=(Bref != Bc)))
    return dict(nom=r["nom"], type=r["type"], d_app=dapp, nb_sigma=len(noy), choix=res)
if __name__ == "__main__":
    src = sys.argv[1]
    data = json.load(open(src)); out = []
    for r in data:
        out.append(instance(r))
    txt = json.dumps(out, ensure_ascii=False, indent=1)
    open("sortie_noyau_theta.json", "w").write(txt)
    lines = []
    for o in out:
        for c in o["choix"]:
            lines.append(f"{o['type']:13s} {o['nom']:15s} d_app={o['d_app']} | degF={c['degF']:3d} rec_dans_F={c['nrec_dans_F']} dimE={c['dimE']} "
                         f"dimKerΘ={c['dimKer']} dimImΘ={c['dimIm']} d_fact(anc)={c['d_fact_ancien']} d_fact={c['d_fact']} "
                         f"1A+1B∈Im={c['un_plus']} 1A-1B∈Im={c['un_moins']} Im⊂kerMσ pour {c['nb_sigma_contenant']} σ ; égal au noyau max={c['egal_noyau_max']}")
    open("sortie_noyau_theta.txt", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print("SHA256 entrée", hashlib.sha256(open(src, 'rb').read()).hexdigest())
