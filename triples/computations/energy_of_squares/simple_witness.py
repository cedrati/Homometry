# Simple witness: three-point relaxation for given n and D, with 0 and D in A and B.
# Variables: moments of degree at most 3 of the 2(D-1) inner positions. Minimum of E(w) with w_t >= 1.
# Usage: python3 simple_witness.py n D "a,b;a,b" seconds. Needs NumPy, SciPy, SCS.
import sys,numpy as np,scipy.sparse as sp,scs,time
from itertools import combinations
from collections import Counter,defaultdict
n,D=int(sys.argv[1]),int(sys.argv[2])
can=lambda a,b,c:tuple(sorted((b-a,c-b)))
# all pairs of twins, only for comparison
H=defaultdict(list)
for mid in combinations(range(1,D),n-2):
    S=(0,)+mid+(D,)
    if S>tuple(D-x for x in reversed(S)):continue
    H[tuple(sorted(Counter(y-x for x,y in combinations(S,2)).items()))].append(S)
real=[]
for g in H.values():
    for A,B in combinations(g,2):
        w=Counter(can(*x) for x in combinations(A,3));w.subtract(Counter(can(*x) for x in combinations(B,3)))
        real.append({k:v for k,v in w.items() if v})
print('n',n,'D',D,'pairs',len(real),'E',sorted(sum(v*v for v in w.values()) for w in real)[:12],flush=True)
if len(sys.argv)<4:sys.exit()
ts=[tuple(map(int,s.split(','))) for s in sys.argv[3].split(';')]
N=2*(D-1);idx={}
for r in range(4):
    for c in combinations(range(N),r):idx[c]=len(idx)
def var(s,x):  # the two ends are always present
    return () if x in(0,D) else (s*(D-1)+x-1,)
mom=lambda *v:idx[tuple(sorted(set(sum(v,()))))]
types=sorted({can(a,b,c) for a,b,c in combinations(range(D+1),3)});ti={t:i for i,t in enumerate(types)}
nv=len(idx)+len(types)+1;W=len(idx);R=nv-1
eq=[];rhs=[]
def add(row,b=0):
    r=defaultdict(float)
    for k,v in row:r[k]+=v
    r={k:v for k,v in r.items() if v}
    if r or b:eq.append(r);rhs.append(b)
add([(idx[()],1)],1)
mult=[()]+[(i,) for i in range(N)]
for s in(0,1):
    for r in range(3):
        for c in combinations(range(N),r):
            add([(mom(c,var(s,x)),1) for x in range(1,D)]+[(idx[c],-(n-2))])
for m in mult:
    for d in range(1,D):
        add([(mom(m,var(s,x),var(s,x+d)),1-2*s) for s in(0,1) for x in range(D+1-d)])
for t in types:
    add([(mom(var(s,a),var(s,b),var(s,c)),1-2*s) for s in(0,1) for a,b,c in combinations(range(D+1),3) if can(a,b,c)==t]+[(W+ti[t],-1)])
ro,co,va=[],[],[]
for i,r in enumerate(eq):
    for k,v in r.items():ro.append(i);co.append(k);va.append(v)
z=len(eq);b=list(rhs);row=z
def blk(rows):
    global row
    for r in rows:
        for k,v in r:ro.append(row);co.append(k);va.append(-v)
        b.append(0.);row+=1
def psd(ent,k):
    blk([[(v,c*(1 if i==j else 2**.5)) for v,c in ent(i,j)] for j in range(k) for i in range(j,k)])
one=row;ro.append(row);co.append(0);va.append(0.);b.append(-1.);row+=1   # w_t>=1, filled in later
# moments of degree at most 3 are nonnegative
blk([[(i,1)] for c,i in idx.items()]);l=row-z
soc=row;blk([[(R,1)]]+[[(W+i,1)] for i in range(len(types))]);q=[row-soc]
V=[()]+[(i,) for i in range(N)];s=[]
for x in range(N):
    ys=[v for v in V if v!=(x,)]
    psd(lambda i,j:[(mom((x,),ys[i],ys[j]),1.)],len(ys));s.append(len(ys))
    def e(i,j):
        a=mom(ys[i],ys[j]);return [(a,1.),(mom((x,),ys[i],ys[j]),-1.)]
    psd(e,len(ys));s.append(len(ys))
c=np.zeros(nv);c[R]=1
print('variables',nv,'constraints',row,flush=True)
for t in ts:
    A=sp.csc_matrix((va+[-1.],(ro+[one],co+[W+ti[t]])),shape=(row,nv))
    t0=time.time();sol=scs.SCS(dict(A=A,b=np.array(b),c=c),dict(z=z,l=l,q=q,s=s),eps_abs=1e-4,eps_rel=1e-4,verbose=False,time_limit_secs=float(sys.argv[4])).solve()
    i=sol['info'];h=[sum(v*v for v in w.values())/w[t]**2 for w in real if t in w]
    print('t',t,i['status'],'bound %.3f (dual %.3f)'%(i['pobj']**2,max(0,i['dobj'])**2),'residuals %.1e %.1e'%(i['res_pri'],i['res_dual']),'| pairs with t',len(h),'min E/w_t^2',min(h) if h else None,'%.0fs'%(time.time()-t0),flush=True)
