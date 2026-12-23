# n = p : aucun support RET de cardinal ≥ 2 ; tout support non vide S a T(S) = H_X(S) = F_p. Domaine : p ∈ {3,5,7}, |A| ≤ 3.
import itertools
for p in (3,5,7):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]; V=range(p)
    ACT=[(w,a) for w in range(1,p) for a in range(p)]
    meet=lambda L1,L2: None if L1[0]==L2[0] else ((L2[1]-L1[1])*inv[(L1[0]-L2[0])%p])%p
    def T(S):
        ls=[(0,v) for v in V]+list(S); return {t for L1,L2 in itertools.combinations(ls,2) if (t:=meet(L1,L2)) is not None}
    def H(S,X): return {meet((0,v),X) for v in V}|{t for L in S if (t:=meet(L,X)) is not None}
    full=set(range(p)); bad=0; ret_ge2=0; ret1=0
    for k in range(1,4):
        for S in itertools.combinations(ACT,k):
            TS=T(S)
            if TS!=full: bad+=1
            for X in ACT:
                if X in S: continue
                if H(S,X)!=full: bad+=1
                if k>=2 and not any(H(S[:i]+S[i+1:],X)<=T(S[:i]+S[i+1:]) for i in range(k)): ret_ge2+=1
                if k==1: ret1+=1   # ∅ n'est pas libre (T(∅)=∅, D_X=F_p) et {Y} est libre
    print(f"p={p} : exceptions à T(S)=H_X(S)=F_p : {bad} ; supports RET de cardinal ≥2 : {ret_ge2} ; supports RET de cardinal 1 : {ret1}")
