import subprocess,sys
pairs=[]
for line in open(sys.argv[1]):
    f=line.split('|'); N,n,m=map(int,f[0].split())
    if m>int(sys.argv[2]): continue
    A=tuple(map(int,f[1].split())); B=tuple(map(int,f[2].split()))
    ta=list(map(int,f[3].split())); tb=list(map(int,f[4].split()))
    sides=[]
    for i in range(m): sides+= [ta[2*i],ta[2*i+1],ta[2*i]+ta[2*i+1]]
    bs=[sides.index(x) for x in tb]
    pairs.append((N,n,m,A,B,f"{m} 1 1 "+' '.join(map(str,ta))+' '+' '.join(map(str,bs))))
mir=lambda S,N: tuple(sorted(N-x for x in S))
ok=0;bad=[];extra=0;tot=0
for p in pairs:
    N,n,m,A,B,l=p
    r=subprocess.run(['./sym24',sys.argv[3]],input=l+"\n",capture_output=True,text=True,env={'SHOW':'1'})
    leaves=[]
    for x in r.stdout.splitlines():
        if x.startswith('LEAF'):
            a,b=x[7:].split('| B:'); leaves.append((tuple(map(int,a.split())),tuple(map(int,b.split()))))
        if x.startswith('line'): stat=x
    if 'unfinished=0' not in stat: print("UNFINISHED",p[:3],stat)
    if any((a,b) in leaves for a in (A,mir(A,N)) for b in (B,mir(B,N))): ok+=1
    else: bad.append((p,stat))
    for s in leaves:
        if not ((s[0] in (A,mir(A,N))) and (s[1] in (B,mir(B,N)))): extra+=1
print("pairs",len(pairs),"found",ok,"lost",len(bad),"other leaves",extra)
for b in bad[:5]: print(b)
