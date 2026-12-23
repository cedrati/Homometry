#!/usr/bin/env python3
"""Contrôle k=6 : paires de diamètre <= DD obtenues par énumération directe (controle_Z6.py) contre membres des
familles admissibles du moteur (paramètres |t| <= TT). Usage : python3 controle_Z6_comparaison.py sortie_moteur DD TT"""
import subprocess, itertools, re, sys
fichier, DD, TT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out = subprocess.run(["python3","controle_Z6.py",str(DD)],capture_output=True,text=True).stdout.splitlines()
print(out[0])
direct = set()
for l in out[1:]:
    sets = [tuple(map(int, s.split())) for s in l.strip().split(" / ")]
    for A, B in itertools.combinations(sets, 2): direct.add(tuple(sorted([A, B])))
ns = {}; exec(open("post_familles.py").read().split("K = int(sys.argv[2])")[0], ns)
K=6; fams=[]; seen=set()
for line in open(fichier):
    if not line.startswith("FAMILLE"): continue
    vecs=[list(map(int,m.split(","))) for m in re.findall(r"\[([-\d,]+)\]",line)]
    key=ns['rref'](vecs)
    if key in seen: continue
    seen.add(key)
    if ns['analyse'](K,vecs)[0]=="ADMISSIBLE": fams.append(vecs)
def cs(S): return min(tuple(sorted(s*x-min(s*y for y in S) for x in S)) for s in (1,-1))
moteur=set()
for vecs in fams:
    P=[[v[i]-v[0] for i in range(K)]+[v[K+i]-v[K] for i in range(K)] for v in vecs]
    P=[r for r in ns['rref'](P) if any(r)]
    for t in itertools.product(range(-TT,TT+1),repeat=len(P)):
        x=[sum(ti*r[j] for ti,r in zip(t,P)) for j in range(12)]
        if any(v.denominator!=1 for v in x): continue
        x=[int(v) for v in x]; a,b=x[:6],x[6:]
        if len(set(a))<6 or len(set(b))<6 or cs(a)==cs(b): continue
        A,B=cs(a),cs(b)
        if max(A)<=DD: moteur.add(tuple(sorted([A,B])))
print(f"paires directes (diam<={DD}): {len(direct)}  membres moteur: {len(moteur)}  non couvertes: {len(direct-moteur)}  moteur hors directes: {len(moteur-direct)}")
