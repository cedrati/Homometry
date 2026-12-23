# Audit exact (entiers) des propositions 1, 2, 3
import random,itertools
from collections import defaultdict,Counter
random.seed(20261223)
def add(a,b,s=1):
    r=defaultdict(int,a)
    for k,v in b.items(): r[k]+=s*v
    return {k:v for k,v in r.items() if v}
def mul(a,b):
    r=defaultdict(int)
    for (i,j),u in a.items():
        for (k,l),v in b.items(): r[(i+k,j+l)]+=u*v
    return {k:v for k,v in r.items() if v}
# monomes y^i z^j ; x=1/(yz)
def sx(q,e=1): return {(-e*i,-e*i):c for i,c in q.items() if c}
def sy(q,e=1): return {(e*i,0):c for i,c in q.items() if c}
def sz(q,e=1): return {(0,e*i):c for i,c in q.items() if c}
def cube(q,e=1): return mul(mul(sx(q,e),sy(q,e)),sz(q,e))
star=lambda f:{(-i,-j):c for (i,j),c in f.items()}
rho=lambda f:{(-j,i-j):c for (i,j),c in f.items()}
sh=lambda f,a,b:{(i+a,j+b):c for (i,j),c in f.items()}
one={0:1,1:-1};dl=mul(mul(sx(one),sy(one)),sz(one))
def pmul(a,b):
    r=defaultdict(int)
    for i,u in a.items():
        for j,v in b.items(): r[i+j]+=u*v
    return {k:v for k,v in r.items() if v}
def div1(n): # n/(1-z), exact
    lo,hi=min(n),max(n);r={};c=0
    for i in range(lo,hi+1): c+=n.get(i,0);r[i]=c
    assert c==0;return {k:v for k,v in r.items() if v}
def E(q1,q2): return add(mul(mul(sx(q2,-1),sy(q1)),sz(q1)),mul(mul(sx(q1,-1),sy(q2)),sz(q2)),-1)
def rnd(n,b): return {0:1,**{i:random.randint(-b,b) for i in range(1,n+1)}}
ev=lambda q:sum(q.values())
ok=n=0;rec=0
while n<300:
    V=rnd(random.randint(2,4),2);q1=rnd(random.randint(0,3),2);q2=rnd(random.randint(0,3),2)
    q2[1]=q2.get(1,0)+ev(q1)-ev(q2)            # q1(1)=q2(1)
    M=40;N=add({(i,0):c for i,c in q1.items() if c},{(M-i,0):c for i,c in q2.items() if c},-1);N={i:c for (i,_),c in N.items()}
    if not N: continue
    Q=div1(N);A=pmul(V,Q);B=pmul({-i:c for i,c in V.items() if c},Q)
    TA,TB=cube(A),cube(B);D=add(add(TA,star(TA)),add(TB,star(TB)),-1)
    v=cube(V);F=add(v,star(v),-1);e=E(q1,q2)
    C0=add(add(cube(q1),cube(q1,-1)),add(cube(q2),cube(q2,-1)),-1)
    # delta.Delta = F.[C0 - somme x^M E - somme x^-M E*]
    X=sh(e,-M,-M);S=dict(C0);t=X
    for _ in range(3): S=add(S,t,-1);S=add(S,star(t),-1);t=rho(t)
    n+=1;ok+=mul(dl,D)==mul(F,S)
print("Prop 1, identite exacte delta.Delta = (v-v*)[C0 - sum x^M E - sum x^-M E*] :",ok,"/",n)
# Prop 2 : collisions
def coll(deg,b):
    seen={};tot=same=bad=zero=0
    P=[{i:c for i,c in enumerate((1,)+t) if c} for t in itertools.product(range(-b,b+1),repeat=deg)]
    for a in P:
        for c in P:
            k=frozenset(E(a,c).items());tot+=1
            if not k: zero+=1;bad+=a!=c;continue
            if k in seen: same+=1
            seen[k]=1
            da=max(a);dc=max(c);assert max(i for (i,_),_ in k)==da+dc
    print(f"Prop 2, degre<={deg}, |coef|<={b}: {tot} couples, E=0 pour {zero} (dont q1!=q2 : {bad}), collisions avec E!=0 : {same}, deg_y E = deg q1+deg q2 toujours")
coll(2,4);coll(3,2);coll(5,1)
print("contre-exemple si q1=q2 : E(1,1)=",E({0:1},{0:1})," E(1+t,1+t)=",E({0:1,1:1},{0:1,1:1}))
print("sans normalisation q(0)=1 : E(-q1,q2)==E(q1,-q2)?",E({0:-1,1:1},{0:1,1:2})=={k:-c for k,c in E({0:1,1:-1},{0:1,1:2}).items()},"; q1->t.q1, q2->t.q2 : E devient (yz).. ",E({1:1,2:1},{1:1,2:2})==sh(E({0:1,1:1},{0:1,1:2}),2,2))
# Prop 3
bad=0
for _ in range(2000):
    d=random.randint(2,6);V=rnd(d,3);V[d]=1;f=cube(V);F=add(f,star(f),-1);pal=all(V.get(i,0)==V.get(d-i,0) for i in range(d+1))
    lev=lambda i,j:max(0,i,j)-min(0,i,j)
    if pal: bad+=bool(F);continue
    L=max(lev(i,j) for i,j in F);bad+=L!=d or any(lev(i,j)==d and len({0,i,j})==2 for i,j in F)
print("Prop 3 (niveau maximal = diam V, coins nuls) : echecs",bad,"/ 2000 ; si V0!=VD, coin =",add(cube({0:1,2:2}),star(cube({0:1,2:2})),-1))
