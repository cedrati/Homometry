import re,sys
from collections import Counter,defaultdict
from itertools import combinations
def move(A,B):
    """B (up to shift/reflection) = (X+s) u Y with A = X u Y. Returns smallest |X| found"""
    A=set(A);N=max(B);best=None
    for e in(1,-1):
        for t in range(-2*N-2,2*N+3):
            g={e*x+t for x in B};Y=A&g;X=A-Y;Z=g-Y
            if not X or len(X)!=len(Z): continue
            s=min(Z)-min(X)
            if {x+s for x in X}==Z and s:
                k=min(len(X),len(Y))
                if best is None or k<best[0]: best=(k,sorted(X),sorted(Y),s)
    return best
def tri(S): return Counter(tuple(sorted((b-a,c-b))) for a,b,c in combinations(sorted(S),3))
st=defaultdict(Counter);ex={}
for l in open(sys.argv[1]):
    m=re.match(r'N=(\d+) n=(\d+) m=(\d+) A=([\d ]+)B=([\d ]+)',l)
    if not m: continue
    N,n,k=map(int,m.groups()[:3]);A,B=[list(map(int,x.split())) for x in m.groups()[3:]]
    r=move(A,B);key='part of %d moved'%r[0] if r else 'NO'
    st[k][(n,key)]+=1
    if n>=10 and (k,key) not in ex: ex[k,key]=(A,B,r)
for k in sorted(st): print('m',k,sorted(st[k].items()))
for k in sorted(ex): print(k,ex[k])
