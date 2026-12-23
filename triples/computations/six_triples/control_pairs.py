import subprocess,re
from collections import Counter,defaultdict
from itertools import combinations
t=lambda X:Counter(tuple(sorted((y-x,z-y))) for x,y,z in combinations(X,3))
L=[];S=[]
for N in range(5,22):
    G=defaultdict(list)
    for s in range(1<<(N-1)):
        s=1|s<<1|1<<N; X=[i for i in range(N+1) if s>>i&1]; R=[N-x for x in X][::-1]
        if R<X: continue
        G[tuple(bin(s&s>>k).count('1') for k in range(1,N+1))].append(X)
    for g in G.values():
        for A,B in combinations(g,2):
            a,b=t(A),t(B);u=list((a-b).elements());v=list((b-a).elements());m=len(u)
            if m>20: continue
            sd=defaultdict(list)
            for i,(p,q) in enumerate(u):
                for h,x in enumerate((p,q,p+q)): sd[x].append(3*i+h)
            bs=[sd[x][0] for p,q in v for x in(p,q)]
            L.append(' '.join(map(str,[m,1,1]+[x for y in u for x in y]+bs)));S.append(len(A))
open('ctl2.txt','w').write('\n'.join(L)+'\n')
o=subprocess.run(['./pairs40','3000000','0','1','v'],stdin=open('ctl2.txt'),capture_output=True,text=True).stdout
r=[l for l in o.split('\n') if l.startswith('id')]
miss=sum(f' n={n}(' not in l for l,n in zip(r,S) if n!=9);m9=sum(f' n={n}(' not in l for l,n in zip(r,S) if n==9);print('n=9 closed by the rule',m9,o.split(chr(10))[-2]);print('pairs',len(L),len(r),'missed',miss,'by size',sorted(Counter(S).items()),'limits',o.count('LIMIT'))
