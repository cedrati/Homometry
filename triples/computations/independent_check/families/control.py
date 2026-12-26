import sys
exec(open('post.py').read().split("def main():")[0])
m=int(sys.argv[1]); fam=sys.argv[2]
F=[]
for line in open(fam):
    v=list(map(int,line.split())); d,k=v[1],v[2]; rays=[tuple(v[3+i*4*m:3+(i+1)*4*m]) for i in range(k)]
    F.append(class_equalities(rays,m))
pts=[]
for fn in sys.argv[3:]:
    for line in open(fn):
        if '|' in line:
            parts=line.split('|'); 
            if int(parts[0].split()[0])!=m: continue
            A=list(map(int,parts[3].split())); B=list(map(int,parts[4].split())); pts.append(tuple(A+B))
        else:
            v=list(map(int,line.split()))
            if len(v)==4*m: pts.append(tuple(v))
bad=0
for x in pts:
    assert check_point(list(x),m) is None, x
    if not any(contained([x],e,m) for e in F): bad+=1; print('NOT COVERED',x)
print('m=%d points %d not covered %d'%(m,len(pts),bad))
