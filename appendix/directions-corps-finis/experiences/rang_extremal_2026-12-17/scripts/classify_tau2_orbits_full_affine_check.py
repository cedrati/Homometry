import re,itertools
p=11
lines=[]
for s in open('/mnt/data/pr16_p11_reproduced.txt'):
 if not s.startswith('TAU2 '): continue
 z=list(map(int,re.findall(r'\d+',s.split('TAU2',1)[1])))
 # 4 lines then X
 M=[(z[i],z[i+1]) for i in range(0,8,2)]; X=(z[8],z[9])
 lines.append((tuple(M),X))

def norm_config(M,X):
 # canonicalize by choosing each active line as Y0 using x''=(x-a)/w, t''=t ; then line x''=t ;
 # Wait this transformation only maps intercept and slope: x''=(x-a)/w maps chosen x=a+wt to x''=t; preserves x=0? shifts x! so not preserving passive. invalid.
 pass
# Group affine stabilizer of passive x=0: t'=A*t+B*x+C, x'=D*x.
# canonicalize transformed configs by sorting line pairs; use all group elems and all valid denominator slopes.
def trans_line(L,A,B,C,D):
 w,a=L; den=(A+B*w)%p
 if den==0: return None
 wp=D*w*pow(den,-1,p)%p
 ap=(D*a - wp*(B*a+C))%p
 return (wp,ap)
def transform_conf(conf,g):
 M,X=conf; A,B,C,D=g
 mm=[trans_line(z,A,B,C,D) for z in M]; xx=trans_line(X,A,B,C,D)
 if xx is None or any(z is None for z in mm): return None
 return (tuple(sorted(mm)),xx)
# Since normalized list includes Y0=(1,0), classify under transformations that send some line to Y0; choose canonical rep across all transformed configs, then sort lines; action can produce no Y0? But any transformed conf still line from Y0 maps to line; normalize using allowable group with C chosen to make intercept 0 and D chosen to make slope 1.
# enumerate A !=0,D!=0,B,C; then retain if resulting support contains Y0. canonical tuple sorted support and X.
allg=[(A,B,C,D) for A in range(1,p) for B in range(p) for C in range(p) for D in range(1,p)]
# reduce to transformations whose output still valid, and Y0 in support

def canon(conf):
 M,X=conf; vals=[]
 for g in allg:
  cc=transform_conf(conf,g)
  if cc is None: continue
  mm,xx=cc
  if (1,0) in mm:
   vals.append((mm,xx))
 return min(vals) if vals else None
reps={}
for conf in lines:
 c=canon(conf); reps.setdefault(c,[]).append(conf)
print('n_tau2',len(lines),'orbits',len(reps),'sizes',sorted(map(len,reps.values())))
for i,(rep, members) in enumerate(reps.items(),1):
 print('\nREP',i,'size',len(members),'M',rep[0],'X',rep[1])
# Verify old representatives mentioned in the previous chat against these two classes.
old1=(((1,0),(2,1),(3,0),(6,3)),(2,10))
old2=(((1,0),(2,1),(3,7),(8,0)),(8,8))
print('old1_class', list(reps).index(canon(old1))+1 if canon(old1) in reps else None)
print('old2_class', list(reps).index(canon(old2))+1 if canon(old2) in reps else None)