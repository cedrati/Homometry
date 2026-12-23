# Meilleur coût de classe (max sur les dilatations de T, formule fermée démontrée) pour les classes de |T| minimal listées dans astar_cout.txt
import re
from math import comb
def cost(T,p):
    T=sorted(T); g=[(T[(i+1)%len(T)]-T[i]-1)%p for i in range(len(T))]
    if len(T)==1: g=[p-1]
    c=0;k=0
    while True:
        N=sum(max(x-k,0) for x in g)
        if N<=1: return c
        c+=N*(N-1)//2; k+=1
def isAP(T,p):
    T=set(T)
    if len(T)<=2: return True
    for d in range(1,p):
        for a in T:
            if {(a+i*d)%p for i in range(len(T))}==T: return True
    return False
blocs=open('astar_cout.txt').read().split('\np=')
for b in blocs:
    h=re.search(r'p=?(\d+) s=(\d+)', 'p='+b if not b.startswith('p=') else b); p,s=int(h.group(1)),int(h.group(2))
    rows=[]
    for m in re.finditer(r'T=\{([\d ]*)\} cout=\d+ libres=(\d+) (.*)',b):
        T=list(map(int,m.group(1).split())); best=max(cost({(mu*t)%p for t in T},p) for mu in range(1,p))
        typ='conc_V' if 'sur V' in m.group(3) else ('conc_horsV' if 'hors' in m.group(3) else 'nonconc')
        rows.append((typ,int(m.group(2))>0,len(T),best,isAP(T,p)))
    from collections import Counter
    C=Counter((r[0],r[1],r[3],r[4]) for r in rows)
    print(f"p={p} s={s} |T|min={rows[0][2]} borne C(p-|T|+1,3)={comb(p-rows[0][2]+1,3)}")
    for k,v in sorted(C.items(),key=lambda x:-x[0][2]): print("   ",k,"x",v)
