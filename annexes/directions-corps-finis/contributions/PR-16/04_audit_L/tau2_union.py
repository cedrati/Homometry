# ERRATUM (17/12/2026) : « minimalité pour l'inclusion » ci-dessous = minimalité PAR RETRAIT (RET), pas INC ni MIN.
# Contrôle ciblé du cas τ = 2 de la synthèse : pour B = réunion des composantes-arbres dans A2,
# (i) les D_Y (Y ∈ B) ne sont jamais tous égaux ; (ii) |U| ≥ n + 1 ; (iii) Pin(t) = ∅ en tout point de concours de ≥ 3 membres de B.
# Domaine : p = 5, tous V (1 ≤ n ≤ 4), |A| ≤ 4, minimalité pour l'inclusion. Code autonome.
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
st=Counter()
for n in range(1,5):
  for V in itertools.combinations(range(p),n):
    for k in range(4,5):
      for A in itertools.combinations(ACT,k):
        E=ev(V,A); TA=set(E)
        for X in ACT:
          if X in A or not Hx(V,A,X)<=TA: continue
          if any(Hx(V,A[:i]+A[i+1:],X)<=set(ev(V,A[:i]+A[i+1:])) for i in range(k)): continue
          pin={t:{i for i in range(k) if all(('a',i) in pr for pr in prs)} for t,prs in E.items()}
          A1={next(iter(s)) for s in pin.values() if len(s)==1}; A2=set(range(k))-A1
          Q=[t for t,s in pin.items() if len(s)==2]
          par=list(range(k))
          def f(x):
            while par[x]!=x: x=par[x]
            return x
          for t in Q:
            i,j=pin[t]; par[f(i)]=f(j)
          comps={}
          for i in range(k): comps.setdefault(f(i),[]).append(i)
          B=[]; tau=0
          for c in comps.values():
            if len(c)>=2 and set(c)<=A2 and sum(1 for t in Q if pin[t]<=set(c))==len(c)-1: tau+=1; B+=c
          if tau!=2: continue
          st['τ=2']+=1
          D={i:frozenset(meet((0,v),A[i]) for v in V) for i in B}
          if len(set(D.values()))==1: st['VIOLATION (i) D tous égaux']+=1
          U=[t for t,s in pin.items() if not s]
          st[f'|U|-n={len(U)-n}']+=1
          ell=len(TA)-n
          st[f'r-(l+1)={k-ell-1}']+=1
          if k==ell+1: st[f'egalite avec |T|={len(TA)}, n={n}']+=1
          if k==ell+1 and 'ex' not in st: st['ex']=1; print('EGALITE tau=2 :',V,A,X,sorted(TA),'U=',sorted(U))
          st[f'|∪D_B|-n={len(frozenset().union(*D.values()))-n}']+=1
          for t,prs in E.items():
            if sum(1 for i in B if any(('a',i) in pr for pr in prs))>=3 and pin[t]: st['VIOLATION (iii)']+=1
print(dict(st))
