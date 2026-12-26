# Note 27, loops: the pairs marked BAD in closed_words_output.txt (up to 24 letters). For each one, search a cut into at least 3 pieces
# such that one matrix D sends every piece A to its partner B in the opposite order: D B = A^T D. A few minutes at most.
import random,sys
P=2**61-1
random.seed(5)
def R():
  a,b,c=[random.randrange(1,P) for _ in'123'];return (a,b,c,(1+b*c)*pow(a,-1,P)%P)
G={'a':R(),'b':R()}
def m(x,y):return ((x[0]*y[0]+x[1]*y[2])%P,(x[0]*y[1]+x[1]*y[3])%P,(x[2]*y[0]+x[3]*y[2])%P,(x[2]*y[1]+x[3]*y[3])%P)
from functools import lru_cache
@lru_cache(None)
def W(s):
  r=(1,0,0,1)
  for c in s:r=m(r,G[c])
  return r
def T(x):return (x[0],x[2],x[1],x[3])
def tr(x):return (x[0]+x[3])%P
def eqs(A,B): # D B = A^T D ; D=(p,q,r,s)
  a=T(A);b=B
  return [[(b[0]-a[0])%P,b[2],-a[1]%P,0],[b[1],(b[3]-a[0])%P,0,-a[1]%P],[-a[2]%P,0,(b[0]-a[3])%P,b[2]],[0,-a[2]%P,b[1],(b[3]-a[3])%P]]
def null(M):
  M=[r[:] for r in M];piv=[];r=0
  for c in range(4):
    k=next((i for i in range(r,len(M)) if M[i][c]%P),None)
    if k is None:continue
    M[r],M[k]=M[k],M[r];iv=pow(M[r][c],-1,P);M[r]=[x*iv%P for x in M[r]]
    for i in range(len(M)):
      if i!=r and M[i][c]:
        f=M[i][c];M[i]=[(x-f*y)%P for x,y in zip(M[i],M[r])]
    piv.append(c);r+=1
  free=[c for c in range(4) if c not in piv];out=[]
  for f in free:
    v=[0]*4;v[f]=1
    for i,c in enumerate(piv):v[c]=-M[i][f]%P
    out.append(v)
  return out
def ok(D,A,B):return m(D,B)==m(T(A),D)
def best(w,x):
  n=len(w);res=None
  for i in range(n):
    a=w[i:]+w[:i]
    for e in range(n):
      b=x[e:]+x[:e]
      for l in range(1,n-1):
        A1,B1=a[:l],b[n-l:]
        if tr(W(A1))!=tr(W(B1)):continue
        for k in range(1,n-l):
          A2,B2=a[l:l+k],b[n-l-k:n-l]
          if tr(W(A2))!=tr(W(B2)):continue
          N=null(eqs(W(A1),W(B1))+eqs(W(A2),W(B2)))
          if len(N)!=1:continue
          D=tuple(N[0])
          f={l+k:[(A1,B1),(A2,B2)]}
          for z in range(l+k,n):
            if z not in f:continue
            for t in range(1,n-z+1):
              A,B=a[z:z+t],b[n-z-t:n-z]
              if ok(D,W(A),W(B)) and (z+t not in f or len(f[z+t])<len(f[z])+1):f[z+t]=f[z]+[(A,B)]
          if n in f and (res is None or len(f[n])>len(res)):res=f[n]
  return res

L=[l.split()[1:] for l in open('closed_words_output.txt') if 'BAD' in l]
from collections import Counter
C=Counter();no=[]
for w,x in L:
  if len(w)>24:continue
  r=best(w,x) or best(w,x[::-1])
  C[len(w),bool(r)]+=1
  if not r:no.append((w,x))
print(sorted(C.items()));print('resisting',no)
