# ERRATUM (17/12/2026) : « minimalité pour l'inclusion » ci-dessous = minimalité PAR RETRAIT (RET), pas INC ni MIN.
# Contrôle indépendant (code neuf, sans réutiliser epinglage.py) des prémisses L1–L4, de la partition
# T' = P1 ⊔ Q ⊔ U, du décompte (★) et du théorème C, sur TOUS les supports minimaux pour l'inclusion.
# Domaine : p premier, tous les V ⊆ F_p avec 1 ≤ |V| ≤ nmax (aucune normalisation), A ⊆ actifs avec |A| ≤ amax,
#           X actif hors de A, X libre sur A et non libre sur A∖{Y} pour tout Y.
# usage : python3 premisses.py p nmax amax
import itertools, sys
from collections import Counter
p,nmax,amax=map(int,sys.argv[1:4])
inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
ACT=[(w,a) for w in range(1,p) for a in range(p)]           # x = a + w t
def meet(L1,L2):                                              # instant de rencontre ou None (pentes égales)
    (w1,a1),(w2,a2)=L1,L2
    return None if w1==w2 else ((a2-a1)*inv[(w1-w2)%p])%p
def witnesses(V,A):                                           # t -> liste de paires témoins (indices : ('h',v) / ('a',i))
    lines=[(('h',v),(0,v)) for v in V]+[(('a',i),L) for i,L in enumerate(A)]
    ev={}
    for (k1,L1),(k2,L2) in itertools.combinations(lines,2):
        t=meet(L1,L2)
        if t is not None: ev.setdefault(t,[]).append((k1,k2))
    return ev
def T(V,A): return set(witnesses(V,A))
def H(V,A,X): return {meet((0,v),X) for v in V}|{t for L in A if (t:=meet(L,X)) is not None}
def free(V,A,X): return H(V,A,X)<=T(V,A)
st=Counter(); viol=[]
for n in range(1,nmax+1):
  for V in itertools.combinations(range(p),n):
    for k in range(1,amax+1):
      for A in itertools.combinations(ACT,k):
        TA=T(V,A)
        for X in ACT:
          if X in A or not H(V,A,X)<=TA: continue
          if any(free(V,A[:i]+A[i+1:],X) for i in range(k)): continue     # minimalité pour l'inclusion
          st['supports minimaux (inclusion)']+=1
          ev=witnesses(V,A)
          pin={t:{i for i in range(k) if all(('a',i) in pr for pr in prs)} for t,prs in ev.items()}
          # L1 : chaque actif épingle un instant
          if not all(any(i in s for s in pin.values()) for i in range(k)): viol.append(('L1',V,A,X))
          # L2 : |Pin| ≤ 2
          if any(len(s)>2 for s in pin.values()): viol.append(('L2',V,A,X))
          # L3 : |Pin|=2 ⇒ témoin unique = les deux actifs, aucune visite
          for t,s in pin.items():
            if len(s)==2:
              i,j=sorted(s)
              if ev[t]!=[(('a',i),('a',j))]: viol.append(('L3',V,A,X,t))
          Qt=[t for t,s in pin.items() if len(s)==2]
          if len({frozenset(pin[t]) for t in Qt})!=len(Qt): viol.append(('L3-arêtes distinctes',V,A,X))
          # L4 : un instant de D_Y n'est épinglé par aucun autre actif
          for i,L in enumerate(A):
            for v in V:
              t=meet((0,v),L)
              if pin[t]-{i}: viol.append(('L4',V,A,X,i,t))
          # partition et (★), τ, théorème C
          P1={t for t,s in pin.items() if len(s)==1}; Q=set(Qt); U={t for t,s in pin.items() if not s}
          A1={next(iter(pin[t])) for t in P1}; A2=set(range(k))-A1
          par=list(range(k))
          def f(x):
            while par[x]!=x: x=par[x]
            return x
          for t in Q:
            i,j=pin[t]; par[f(i)]=f(j)
          comps={}
          for i in range(k): comps.setdefault(f(i),[]).append(i)
          tau=0
          for c in comps.values():
            e=sum(1 for t in Q if pin[t]<=set(c))
            if len(c)>=2 and e==len(c)-1 and set(c)<=A2: tau+=1
          if any(i in A2 and not any(i in pin[t] for t in Q) for i in range(k)): viol.append(('A2 isolé',V,A,X))
          Tp=len(TA); ell=Tp-n
          if Tp < k-tau+len(U): viol.append(('(★)',V,A,X))
          if k > ell+max(1,tau): viol.append(('théorème C',V,A,X))
          if k > ell+1: viol.append(('CONJECTURE r≤ℓ′+1',V,A,X))
          st[f'tau={tau}']+=1
          # le support est-il de taille minimum ? (C est énoncé pour un support minimal ; on teste aussi l'inclusion)
print(f"p={p}, 1≤n≤{nmax}, |A|≤{amax} :",dict(st),"; violations :",len(viol))
for v in viol[:5]: print("  ",v)
