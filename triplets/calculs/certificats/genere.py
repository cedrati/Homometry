# Produit certificat.json : pour chaque classe de systemes, un arbre dont chaque feuille porte une combinaison entiere explicite.
import json,sys
from fractions import Fraction as Q
from itertools import combinations,permutations,product
from math import lcm
from functools import lru_cache
m=int(sys.argv[1]) if len(sys.argv)>1 else 3
n=2*m
def rref(rows,w):
    M=[list(map(Q,r)) for r in rows];p=[];r=0
    for c in range(w):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r];v=M[r][c];M[r]=[x/v for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                z=M[i][c];M[i]=[x-z*y for x,y in zip(M[i],M[r])]
        p.append(c);r+=1
    return M,p
def ker(rows,w):
    M,p=rref(rows,w);B=[]
    for f in range(w):
        if f in p:continue
        v=[Q(0)]*w;v[f]=Q(1)
        for i,c in enumerate(p):v[c]=-M[i][f]
        B.append(v)
    return B
def comb(E,t): # coefficients l avec somme l_i E_i = t
    k=len(E);M,p=rref([[E[i][c] for i in range(k)]+[t[c]] for c in range(n)],k+1)
    assert k not in p;l=[Q(0)]*k
    for i,c in enumerate(p):l[c]=M[i][k]
    return l
def dot(a,b):return sum(x*y for x,y in zip(a,b))
side=[]
for i in range(m):
    p=[0]*n;p[2*i]=1;q=[0]*n;q[2*i+1]=1;side+=[p,q,[a+b for a,b in zip(p,q)]]
def farkas(ev):
    """ev : longueurs dans la base du sous-espace. rend {j:mu} mu>0, somme nulle, ou None si faisable"""
    d=len(ev[0]) if ev else 0
    u={}
    for j,e in enumerate(ev):u.setdefault(e,j)
    f=list(u)
    for e in f:
        if not any(e):return {u[e]:Q(1)}
    for s in range(2,d+2):
        for S in combinations(f,s):
            K=ker([[e[c] for e in S] for c in range(d)],s)
            for v in K if len(K)==1 else []:
                if all(x>0 for x in v):return dict(zip([u[e] for e in S],v))
                if all(x<0 for x in v):return dict(zip([u[e] for e in S],[-x for x in v]))
    return None
def ints(l):
    k=lcm(*[x.denominator for x in l]) if l else 1;return k,[int(x*k) for x in l]
stats={'I':0,'T':0,'S':0}
def leaf(E,F):
    B=ker(E,n);ev=[tuple(dot(f,b) for b in B) for f in F]
    mu=farkas(ev)
    if mu is not None:
        t=[-sum(c*F[j][k] for j,c in mu.items()) for k in range(n)];l=comb(E,t);k,z=ints(list(mu.values())+l);r=len(mu)
        return ['I',[[j,z[i]] for i,j in enumerate(mu)],z[r:]],B
    for i in range(m):
        for j in range(m,2*m):
            for s in(0,1):
                a=[ [x-y for x,y in zip(F[2*i+e],F[2*j+(e^s)])] for e in(0,1)]
                if all(dot(x,b)==0 for x in a for b in B):
                    c=[ints(comb(E,x)) for x in a];return ['T',i,j,s,c],B
    return None,B
def build(E,F,V,L=None):
    L=L or leaf(E,F);lf,B=L
    if lf:stats[lf[0]]+=1;return lf
    g={}
    for i,v in enumerate(V):
        e=tuple(dot(v,b) for b in B)
        if any(e):
            s=1
            if next(x for x in e if x)<0:e=tuple(-x for x in e);s=-1
            g.setdefault(e,[]).append((i,s))
    best=None
    for e,G in g.items():
        if len(G)%2==0:continue
        i0,s0=G[0];ch=[('0',V[i0])]
        inG={i for i,_ in G}
        for h,H in g.items():
            if h==e:continue
            for sg in(1,-1):ch.append(((H,sg*s0),[x-sg*s0*H[0][1]*y for x,y in zip(V[i0],V[H[0][0]])]))
        res=[(c,eq,leaf(E+[eq],F)) for c,eq in ch];score=(sum(1 for r in res if r[2][0] is None),len(res))
        if best is None or score<best[0]:best=(score,i0,s0,G,res)
        if score[0]==0:break
    assert best,"SOLUTION"
    _,i0,s0,G,res=best;stats['S']+=1
    # groupe impair : preuve que v_g = +-v_i0
    grp=[[i,s*s0,ints(comb(E,[x-s*s0*y for x,y in zip(V[i],V[i0])]))] for i,s in G[1:]]
    # enfants : un par classe de valeurs ; les autres membres de la classe sont relies au representant par une preuve
    kids=[]
    for c,eq,Lf in res:
        t=build(E+[eq],F,V,Lf)
        if c=='0':kids.append(['0',t])
        else:
            H,sg=c;h0,t0=H[0];kids.append([h0,sg*t0,t])
    classes=[[H[0][0],[[i,s*H[0][1],ints(comb(E,[x-s*H[0][1]*y for x,y in zip(V[i],V[H[0][0]])]))] for i,s in H[1:]]] for e,H in g.items() if (i0,s0)!=H[0]]
    nul=[[i,ints(comb(E,V[i]))] for i in range(len(V)) if all(dot(V[i],b)==0 for b in B)]
    return ['S',i0,grp,classes,nul,kids]
def parts(r):
    if not r:yield ();return
    a=r[0]
    for b,c in combinations(r[1:],2):
        R=[x for x in r if x not in(a,b,c)]
        for z in parts(R):
            for t in((a,b,c),(b,a,c),(c,a,b)):yield (t,)+z
G=[]
for pm in permutations(range(m)):
    for sw in product((0,1),repeat=m):G.append([3*pm[x//3]+(x%3 if x%3==2 or not sw[x//3] else 1-x%3) for x in range(3*m)])
def key(z):return min(tuple(sorted((g[a],)+tuple(sorted((g[b],g[c]))) for a,b,c in z)) for g in G)
cl=sorted({key(z) for z in parts(list(range(3*m)))})
out=[]
for z in cl:
    F=[side[3*i+j] for i in range(m) for j in(0,1)]+[side[x] for t in z for x in t[1:]]
    E=[[a-b-c for a,b,c in zip(side[t[0]],side[t[1]],side[t[2]])] for t in z]
    V=[]
    for i in range(2*m):
        p,q=F[2*i],F[2*i+1];V+=[[2*a+b for a,b in zip(p,q)],[a+2*b for a,b in zip(p,q)],[a-b for a,b in zip(p,q)]]
    out.append([z,build(E,F,V)])
json.dump({'m':m,'classes':out},open(f'certificat_m{m}.json','w'),separators=(',',':'))
print("m",m,"classes",len(out),"noeuds",stats)
