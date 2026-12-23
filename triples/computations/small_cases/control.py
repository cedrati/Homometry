import subprocess,re,sys
from collections import Counter,defaultdict
from itertools import combinations
t=lambda X:Counter(tuple(sorted((y-x,z-y))) for x,y,z in combinations(X,3))
lines=[];pairs=[]
for N in range(5,22):
    G=defaultdict(list)
    for s in range(1<<(N-1)):
        s=1|s<<1|1<<N; X=[i for i in range(N+1) if s>>i&1]; R=[N-x for x in X][::-1]
        if R<X: continue
        d=tuple(bin(s&s>>k).count('1') for k in range(1,N+1)); G[d].append(X)
    for g in G.values():
        for A,B in combinations(g,2):
            a,b=t(A),t(B); u,v=list((a-b).elements()),list((b-a).elements())
            lines.append(' '.join(f'({p} 0)({q} 0)' for p,q in u+v)); pairs.append((A,B,len(u)))
open('ctl.txt','w').write('\n'.join(lines)+'\n')
r=subprocess.run(['./ctl','0','3000000','ctl.txt'],input='\n'.join(f'{i+1} 1 0' for i in range(len(lines))),capture_output=True,text=True).stdout
cur=set();i=0;miss=0;big=0;ns=Counter()
for l in r.split('\n'):
    if 'LIMIT' in l: print(l)
    m=re.match(r'\s+PAIR n=\d+ A=(.*) B=(.*)',l)
    if m: cur.add(tuple(tuple(sorted(int(x) for x in re.findall(r'\((-?\d+),',z))) for z in m.groups()))
    if l.startswith('family'):
        A,B,k=pairs[i]; hit=(tuple(A),tuple(B)) in cur; miss+=not hit; ns[len(A)]+=1; cur=set(); i+=1
print('real pairs',len(pairs),'treated',i,'missed',miss,'by size',dict(sorted(ns.items())))
