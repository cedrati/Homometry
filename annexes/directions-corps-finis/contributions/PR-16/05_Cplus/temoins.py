# Vérification autonome des deux témoins (ChatGPT F7 ; Claude F5) : sous-ensembles libres, T', pins, τ.
import itertools
def analyse(p,V,A,X,nom):
    inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
    meet=lambda L1,L2: None if L1[0]==L2[0] else ((L2[1]-L1[1])*inv[(L1[0]-L2[0])%p])%p
    def ev(S):
        ls=[(('h',v),(0,v)) for v in V]+[(('a',i),L) for i,L in S]; e={}
        for (k1,L1),(k2,L2) in itertools.combinations(ls,2):
            t=meet(L1,L2)
            if t is not None: e.setdefault(t,[]).append((k1,k2))
        return e
    Hx=lambda S:{meet((0,v),X) for v in V}|{t for _,L in S if (t:=meet(L,X)) is not None}
    IA=list(enumerate(A))
    libres=[tuple(i for i,_ in S) for k in range(len(A)+1) for S in itertools.combinations(IA,k) if Hx(S)<=set(ev(S))]
    E=ev(IA); pin={t:sorted({i for i,_ in IA if all(('a',i) in pr for pr in prs)}) for t,prs in E.items()}
    print(f"{nom} : p={p} V={V} A={A} X={X}")
    print(f"   T'={sorted(E)} |T'|={len(E)} ℓ'={len(E)-len(V)} ; pins={pin}")
    print(f"   sous-ensembles (indices) sur lesquels X est libre : {libres}")
    print(f"   minimal par retrait : {all(tuple(j for j in range(len(A)) if j!=i) not in libres for i in range(len(A)))} ;"
          f" minimal pour l'inclusion (aucune partie propre libre) : {[s for s in libres if len(s)<len(A)]==[]} ;"
          f" rang r(X,A) = {min(len(s) for s in libres)}")
analyse(7,[0],[(1,0),(1,1),(2,0),(2,2)],(4,0),"Témoin ChatGPT (F7)")
analyse(5,[0,1],[(1,0),(1,1),(4,0),(4,1)],(1,2),"Témoin Claude (F5)")
