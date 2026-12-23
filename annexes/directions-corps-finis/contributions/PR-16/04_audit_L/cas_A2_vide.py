# ERRATUM (17/12/2026) : « minimalité pour l'inclusion » ci-dessous = minimalité PAR RETRAIT (RET), pas INC ni MIN.
# Cas A2 = ∅ : (★) seule est-elle insuffisante, et l'injection |T'| ≥ n + r − 1 tient-elle ?
# Domaine : p = 5, tous V (1 ≤ n ≤ 4, sans normalisation), |A| ≤ 4, minimalité pour l'inclusion. Code autonome.
import itertools
from collections import Counter
p=5; inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
ACT=[(w,a) for w in range(1,p) for a in range(p)]
def meet(L1,L2):
    (w1,a1),(w2,a2)=L1,L2
    return None if w1==w2 else ((a2-a1)*inv[(w1-w2)%p])%p
def ev(V,A):
    lines=[(('h',v),(0,v)) for v in V]+[(('a',i),L) for i,L in enumerate(A)]; e={}
    for (k1,L1),(k2,L2) in itertools.combinations(lines,2):
        t=meet(L1,L2)
        if t is not None: e.setdefault(t,[]).append((k1,k2))
    return e
def Hx(V,A,X): return {meet((0,v),X) for v in V}|{t for L in A if (t:=meet(L,X)) is not None}
st=Counter(); ex=None
for n in range(1,5):
  for V in itertools.combinations(range(p),n):
    for k in range(1,5):
      for A in itertools.combinations(ACT,k):
        E=ev(V,A); TA=set(E)
        for X in ACT:
          if X in A or not Hx(V,A,X)<=TA: continue
          if any(Hx(V,A[:i]+A[i+1:],X)<=set(ev(V,A[:i]+A[i+1:])) for i in range(k)): continue
          pin={t:{i for i in range(k) if all(('a',i) in pr for pr in prs)} for t,prs in E.items()}
          if len({next(iter(s)) for s in pin.values() if len(s)==1})<k: continue
          U=[t for t,s in pin.items() if not s]
          st['A2 vide']+=1
          if len(U)<=n-2:
            st['A2 vide et |U| <= n-2 ((★) strictement plus faible que r <= l+1)']+=1
            if ex is None or len(V)>len(ex[0]): ex=(V,A,X,sorted(TA),len(U))
          if len(TA) < n+k-1: st['VIOLATION injection']+=1
print("p=5, 1<=n<=4, |A|<=4, minimalite par inclusion :",dict(st))
print("exemple (V, A, X, T', |U|) :",ex)
