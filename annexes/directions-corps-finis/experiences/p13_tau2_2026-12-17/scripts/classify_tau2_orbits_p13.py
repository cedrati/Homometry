import re, itertools, collections
p=13
path='p13_exhaustive_output.txt'
rows=[]
for s in open(path):
    if not s.startswith('TAU2 '):
        continue
    z=list(map(int,re.findall(r'\d+',s.split('TAU2',1)[1])))
    M=[(z[i],z[i+1]) for i in range(0,8,2)]
    X=(z[8],z[9])
    rows.append((tuple(M),X))

def natural_transform(conf, base_index, gamma):
    M,X=conf
    wb,ab=M[base_index]
    def tr(line):
        w,a=line
        wn=w*pow(wb,-1,p)%p
        an=gamma*(a-wn*ab)%p
        return wn,an
    return tuple(sorted([tr(z) for i,z in enumerate(M) if i!=base_index]+[(1,0)])),tr(X)

def partition_by_neighbors(configs, neighbors):
    unseen=set(configs); orbits=[]
    while unseen:
        seed=min(unseen); orbit=set(); stack=[seed]
        while stack:
            q=stack.pop()
            if q in orbit: continue
            orbit.add(q)
            for z in neighbors(q):
                if z in configs and z not in orbit: stack.append(z)
        unseen-=orbit; orbits.append((seed,orbit))
    return sorted(orbits,key=lambda q:q[0])

rowset=set(rows)
natural=partition_by_neighbors(rowset,lambda q:(natural_transform(q,b,g) for b in range(4) for g in range(1,p)))
print('natural:',len(rows),'distinct',len(rowset),'orbits',len(natural),'sizes',[len(o) for _,o in natural])
for i,(rep,orb) in enumerate(natural,1): print('natural_rep',i,rep)

# Full affine maps preserving the horizontal foliation and h_0:
# t'=A*t+B*x+C, x'=D*x, A,D != 0.
def transform_line(line,A,B,C,D):
    w,a=line; den=(A+B*w)%p
    if den==0: return None
    wp=D*w*pow(den,-1,p)%p
    ap=(D*a-wp*(B*a+C))%p
    return wp,ap

def full_neighbors(conf):
    M,X=conf
    for A in range(1,p):
      for B in range(p):
       for C in range(p):
        for D in range(1,p):
         mm=[transform_line(z,A,B,C,D) for z in M]
         xx=transform_line(X,A,B,C,D)
         if xx is None or any(z is None for z in mm): continue
         mm=tuple(sorted(mm))
         if (1,0) in mm: yield mm,xx

full=partition_by_neighbors(rowset,full_neighbors)
print('full_affine:',len(full),'orbits',len(full),'sizes',[len(o) for _,o in full])
for i,(rep,orb) in enumerate(full,1): print('full_rep',i,rep)

# Marked affine invariant of the five visit times. For V={0}, d(Y)=-a/w.
def visit(L):
    w,a=L
    return -a*pow(w,-1,p)%p

def marked_visit_invariant(M,X):
    counts=collections.Counter(visit(L) for L in M)
    repeated=[d for d,c in counts.items() if c==2]
    singles=[d for d,c in counts.items() if c==1]
    if len(repeated)!=1 or len(singles)!=2: return None
    d=repeated[0]; z=visit(X)
    u,v=singles
    def norm(q):
        den=pow((u-d)%p,-1,p)
        r=(v-d)*den%p; s=(z-d)*den%p
        return r,s
    r,s=norm(0)
    return tuple(sorted(((r,s),(pow(r,-1,p),(s*pow(r,-1,p))%p))))

inv_hist=collections.Counter(marked_visit_invariant(M,X) for M,X in rows)
print('marked_visit_invariant_counts:',dict(inv_hist))
print('slope_pattern_counts:',collections.Counter((tuple(sorted(collections.Counter(w for w,a in M).values(),reverse=True)), X[0] in {w for w,a in M}) for M,X in rows))