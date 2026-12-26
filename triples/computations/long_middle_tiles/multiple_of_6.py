# Note 29: every step of the proof of Theorem 1, on 3,000 random pairs of polynomials.
import numpy as np, itertools, random
from scipy.signal import convolve2d
R=14  # offset
def br(p,rev=False):
  # <p>(x,y)=p(x)p(y)p(1/(xy)) as array indexed [i+off, j+off]
  d=len(p)-1; c=p[::-1] if rev else p
  off=d; A=np.zeros((3*d+1,3*d+1),dtype=np.int64)
  for i,a in enumerate(c):
    if not a: continue
    for j,b in enumerate(c):
      if not b: continue
      for k,cc in enumerate(c):
        if cc: A[i-k+off,j-k+off]+=a*b*cc
  return A
def U(p): return br(p)-br(p,True)
def divD(P):
  # divide by D=(1-x)(1-y)(1-1/(xy)) ; P = -W D  -> return W (sign irrelevant for counts)
  Q=np.cumsum(P,axis=0)          # /(1-x)
  Q=np.cumsum(Q,axis=1)          # /(1-y)
  n=Q.shape[0];S=np.zeros_like(Q)  # /(1-1/(xy)): S(a,b)=sum_k Q(a+k,b+k)
  for a in range(n-1,-1,-1):
    for b in range(n-1,-1,-1):
      S[a,b]=Q[a,b]+(S[a+1,b+1] if a+1<n and b+1<n else 0)
  return S
random.seed(3)
def rnd(d,c):return tuple([random.randint(-c,c) for _ in range(d+1)])
N=0;mn=None
while N<3000:
  b=rnd(random.randint(2,6),random.choice((1,2,5)));u=rnd(random.randint(1,6),random.choice((1,2,5)))
  w=divD(U(b));
  if not w.any():continue
  N+=1;db,du=len(b)-1,len(u)-1;c=db+du
  h=convolve2d(w,br(u));H={(i-c,j-c):int(v) for (i,j),v in np.ndenumerate(h) if v}
  Wd={(i-db,j-db):int(v) for (i,j),v in np.ndenumerate(w) if v}
  # exponents (i,j) means x^i y^j z^0
  ax=lambda i,j:i==0 or j==0 or i==j
  root=lambda i,j:i==-j or j==2*i or i==2*j
  assert all(v%2==0 for (i,j),v in Wd.items() if ax(i,j)),'step1'
  tot=sum(H.values());rho=sum(v for (i,j),v in H.items() if root(i,j))
  assert (tot-rho)%12==0,'step2/3'
  ws={}
  for (i,j),v in Wd.items():ws[i+j]=ws.get(i+j,0)+v
  assert all(v%2==0 for v in ws.values()) and all(ws.get(-k,0)==v for k,v in ws.items()),'step3'
  g=convolve2d(w,U(u));n1=int(np.abs(g).sum());assert n1%24==0
  if abs(sum(b))==1==abs(sum(u)) and n1:mn=min(mn or 1e9,n1)
  if (len(H)):
    q=((tot-rho)//6)%2;assert q==(n1//12)%2
print('all steps checked on',N,'random pairs, coefficients up to 5; min norm',mn)
