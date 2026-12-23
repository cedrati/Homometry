# Test de l'argument « direction ordinaire ⇒ conjecture générale » :
#  (G1) pour TOUTE configuration P = passives (0,v) ∪ actifs (w,a) [w ≠ 0], si un instant fini a une unique paire témoin,
#       alors |T| ≥ |P| − 1, où T = instants (directions finies) déterminés ;        (indépendant de X et de la minimalité)
#  (G2) sur tous les supports RET : Q ≠ ∅ ⇒ |T′| ≥ n + |A| − 1 ; Q = ∅ ⇒ τ = 0 ; et |A| ≤ ℓ′ + 1.
import itertools, sys
from collections import Counter
def run(p,nmax,amax):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
    ACT=[(w,a) for w in range(1,p) for a in range(p)]
    meet=lambda L1,L2: None if L1[0]==L2[0] else ((L2[1]-L1[1])*inv[(L1[0]-L2[0])%p])%p
    st=Counter()
    for n in range(0,nmax+1):
      for V in itertools.combinations(range(p),n):
        Vl=[(0,v) for v in V]
        for k in range(1,amax+1):
          for A in itertools.combinations(ACT,k):
            lines=Vl+list(A); ev={}
            for i,j in itertools.combinations(range(len(lines)),2):
                t=meet(lines[i],lines[j])
                if t is not None: ev.setdefault(t,[]).append((i,j))
            T=set(ev); ordinary=any(len(v)==1 for v in ev.values())
            if ordinary:
                st['G1 configs']+=1
                if len(T)<len(lines)-1: st['G1 VIOLATION']+=1; print('G1',p,V,A)
            # supports RET
            for X in ACT:
                if X in A: continue
                H=lambda S:{meet((0,v),X) for v in V}|{t for L in S if (t:=meet(L,X)) is not None}
                Tof=lambda S:{t for L1,L2 in itertools.combinations(Vl+list(S),2) if (t:=meet(L1,L2)) is not None}
                if not H(A)<=T: continue
                if any(H(A[:i]+A[i+1:])<=Tof(A[:i]+A[i+1:]) for i in range(k)): continue
                st['RET']+=1
                Qn=sum(1 for t,prs in ev.items() if len(prs)==1 and all(n<=a for pr in prs for a in pr) )  # paire unique actif-actif
                if Qn>0:
                    if len(T)<n+k-1: st['G2 VIOLATION Q']+=1
                if k>len(T)-n+1: st['VIOLATION r<=l+1']+=1
    print(f"p={p} n<={nmax} |A|<={amax} :",dict(st)); sys.stdout.flush()
run(5,4,4); run(7,2,3)
