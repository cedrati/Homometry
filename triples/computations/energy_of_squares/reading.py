# Witness with squares: E - c w_t^2 = sum of squares of g + equations up to degree 6.
# g: degree at most 3, odd when A and B are exchanged, even under the two flips.
# Usage: python3 reading.py n D "a,b;a,b" seconds ("0,0": all types). Needs NumPy, SciPy, SCS, and ./elim.
import sys,time,numpy as np,scipy.sparse as sp,scs
from itertools import combinations
from collections import defaultdict
from independent import pairs,can
TAG=sys.argv[1]+'_'+sys.argv[2]
n,D=int(sys.argv[1]),int(sys.argv[2]);lim=float(sys.argv[4]);ts=[tuple(map(int,s.split(','))) for s in sys.argv[3].split(';')]
k=D-1;F=(1<<k)-1;t0=time.time()
rev=[0]*(1<<k)
for x in range(1,1<<k):rev[x]=(rev[x>>1]>>1)|((x&1)<<(k-1))
def imgs(m):
    a,b=m&F,m>>k;ra,rb=rev[a],rev[b]
    return [(a|b<<k,1),(ra|b<<k,1),(a|rb<<k,1),(ra|rb<<k,1),(b|a<<k,-1),(rb|a<<k,-1),(b|ra<<k,-1),(rb|ra<<k,-1)]
memo={}
def cano(m):
    r=memo.get(m)
    if r is None:
        I=imgs(m);r=min(x for x,_ in I)
        for x,_ in I:memo[x]=r
    return r
idx={}
def V(m):
    return idx.setdefault(cano(m),len(idx))
def mons(d):
    for r in range(d+1):
        for c in combinations(range(2*k),r):yield sum(1<<i for i in c)
bit=lambda s,x:0 if x in(0,D) else 1<<(s*k+x-1)
types=sorted({can(a,b,c) for a,b,c in combinations(range(D+1),3)})
cop={t:[bit(0,a)|bit(0,b)|bit(0,c) for a,b,c in combinations(range(D+1),3) if can(a,b,c)==t] for t in types}
basis=[];seen=set()
for m in mons(3):
    if cano(m)!=m or m in seen:continue
    seen.add(m);s=defaultdict(int)
    for x,c in imgs(m):s[x]+=c
    if any(s.values()):basis.append((m,[(x,c) for x,c in s.items() if c]))
def w2(t):
    r=defaultdict(float)
    for x in cop[t]:
        for y in cop[t]:r[V(x|y)]+=2;r[V(x|(y<<k))]-=2
    return {a:b for a,b in r.items() if b}
for m in mons(6):V(m)
nv=len(idx);print('n',n,'D',D,'moments',nv,'basis',len(basis),'%.0fs'%(time.time()-t0),flush=True)
eq=[];have=set()
def add(r):
    r={a:b for a,b in r.items() if b}
    if r:
        h=frozenset(r.items())
        if h not in have:have.add(h);eq.append(r)
for m in mons(5):
    if cano(m)!=m:continue
    for s in(0,1):
        r=defaultdict(float);r[V(m)]-=n-2
        for x in range(1,D):r[V(m|bit(s,x))]+=1
        add(r)
for m in mons(4):
    if cano(m)!=m:continue
    for d in range(1,D):
        r=defaultdict(float)
        for x in range(D+1-d):
            for s in(0,1):r[V(m|bit(s,x)|bit(s,x+d))]+=1-2*s
        add(r)
print('equations',len(eq),'%.0fs'%(time.time()-t0),flush=True)
import subprocess,os
# order: small degrees first (small indices stay free)
pop=[0]*nv
for m,i in idx.items():pop[i]=bin(m).count('1')
pe=np.argsort(np.array(pop),kind='stable');inv=np.empty(nv,int);inv[pe]=np.arange(nv)
with open('e'+TAG,'w') as f:
    f.write(f'{nv} {len(eq)}\n')
    for r in eq:f.write(str(len(r))+' '+' '.join(f'{inv[a]} {int(b)}' for a,b in r.items())+'\n')
print('export %.0fs'%(time.time()-t0),flush=True)
subprocess.run(['./elim','e'+TAG,'r'+TAG],check=True)
L=open('r'+TAG).read().split('\n');free=list(map(int,L[1].split()));fi={x:i for i,x in enumerate(free)};d=len(free)
ex=[None]*nv
for x in free:ex[x]={fi[x]:1.}
for l in L[2:]:
    if l:
        l=l.split();ex[int(l[0])]={fi[int(l[i])]:float(l[i+1]) for i in range(2,len(l),2)}
ro,co,va=[],[],[]
for i in range(nv):
    for a,b in ex[inv[i]].items():ro.append(i);co.append(a);va.append(b)
Z=sp.csr_matrix((va,(ro,co)),shape=(nv,d))
N=len(basis);nr=[sum(c*c for _,c in g)**.5 for _,g in basis]
ro,co,va=[],[],[];pos=[];row=0
for j in range(N):
    for i in range(j,N):
        for y,c in basis[j][1]:ro.append(row);co.append(V(basis[i][0]|y));va.append(8*c/nr[i]/nr[j])
        pos.append((i,j));row+=1
G=(sp.csr_matrix((va,(ro,co)),shape=(row,nv))@Z).tocsc();G.data[abs(G.data)<1e-11]=0;G.eliminate_zeros()
print('Gram matrix in the free unknowns',G.shape,'nnz',G.nnz,'%.0fs'%(time.time()-t0),flush=True)
# useful directions of the basis, from random functionals
rng=np.random.default_rng(1);pi=np.array([p[0] for p in pos]);pj=np.array([p[1] for p in pos])
S=np.zeros((N,N))
for _ in range(6):
    g=G@rng.standard_normal(d);M=np.zeros((N,N));M[pi,pj]=g;M[pj,pi]=g;S+=M@M
ev,U=np.linalg.eigh(S);keep=ev>1e-9*ev[-1];U=U[:,keep];K=U.shape[1]
used=np.unique(G.indices if False else sp.csc_matrix(G).nonzero()[1]);print('reduced basis',K,'spectrum at the cut',ev[~keep][-1:]/ev[-1],ev[keep][:1]/ev[-1],'unknowns seen by the Gram matrix',len(used),flush=True)
H=np.zeros((K*(K+1)//2,len(used)));tl=[(i,j) for j in range(K) for i in range(j,K)];I=np.array([x[0] for x in tl]);J=np.array([x[1] for x in tl]);Gd=G[:,used].toarray()
for q in range(len(used)):
    M=np.zeros((N,N));M[pi,pj]=Gd[:,q];M[pj,pi]=Gd[:,q];M=U.T@M@U;H[:,q]=M[I,J]
# independent combinations
u,s,vt=np.linalg.svd(H.T@H);rk=(s>1e-11*s[0]).sum();print('dimension of the Gram matrix',rk,'%.0fs'%(time.time()-t0),flush=True)
X=vt[:rk].T;H=H@X
def lin(t):
    r=np.zeros(nv)
    for a,b in w2(t).items():r[a]+=b
    r=(r@Z)[used] ; z=r@X; assert np.linalg.norm(z@X.T-r)<1e-6*(1+np.linalg.norm(r)),'w2 hors du Gram';return z

P=pairs(n,D);real=P[0]
# functional l(w_s w_t)
def bil(s,t):
    r=np.zeros(nv)
    for x in cop[s]:
        for y in cop[t]:r[V(x|y)]+=2;r[V(x|(y<<k))]-=2
    return (r@Z)[used]@X
T=len(types);BB=np.array([[bil(s,t) for t in types] for s in types]) # T,T,rk
print('types',T)
nul=[i for i in range(T) if abs(BB[i,i]).max()<1e-7];print('types excluded by the equations:',[types[i] for i in nul])
import scs
Hs=H*np.where(I==J,1,2**.5)[:,None]
def opt(c,cons):
    A=sp.csc_matrix(np.vstack([np.array([a for a,_ in cons]),-Hs]));b=np.r_[[v for _,v in cons],np.zeros(len(I))]
    s=scs.SCS(dict(A=A,b=b,c=c),dict(z=len(cons),s=[K]),eps_abs=1e-7,eps_rel=1e-7,verbose=False,time_limit_secs=8).solve();return s['info']['status'],s['info']['pobj'],s['x']
t0i=types.index((1,2));cons=[(BB[t0i,t0i],1.)]
st,o,x=opt(np.zeros(rk),cons)
print(st);print('solution found: l(w_s w_12), compared with the real pair')
for i,s in enumerate(types):
    v=BB[i,t0i]@x;d=BB[i,i]@x
    tr_=real.get(s,0)*real[(1,2)]
    if abs(d)>1e-4 or tr_:print(' ',s,'l(w_s^2)=%.4f l(w_s w_12)=%.4f real %d'%(d,v,tr_))
# uniqueness: smallest and largest value of random functionals
rng=np.random.default_rng(3)
for _ in range(3):
    c=rng.standard_normal(rk);a=opt(c,cons);b=opt(-c,cons);print('interval',a[0],a[1],b[0],-b[1])
# without squares: is w_s = +- w_12 exact?
for i,s in enumerate(types):
    if real.get(s):
        e=real[s]*real[(1,2)];r=BB[i]-e*BB[t0i];print(' link',s,'exact from the equations alone:',abs(r).max()<1e-6)
M=np.zeros((K,K))
g=H@x;M[I,J]=g;M[J,I]=g;print('rank of the Gram matrix found',(np.linalg.eigvalsh(M)>1e-5*np.linalg.eigvalsh(M)[-1]).sum(),'of',K)
