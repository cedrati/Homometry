# Contrôle (annexe, ne sert pas de preuve) du lemme U ⊇ ∪_{Y∈B} D_Y et |U| ≥ n+τ−1 sur les témoins τ=2 de abstrait.txt
from epinglage import *
cas=[(11,[0],[(1,0),(2,1),(3,0),(6,3)],(2,10)),(13,[0],[(1,0),(1,1),(6,1),(9,8)],(1,8)),
     (11,[0,1],[(1,0),(1,2),(6,1),(6,6)],(3,6)),(11,[0,1,2],[(1,0),(1,1),(5,1),(10,0)],(8,4))]
for p,V,M,X in cas:
    A=minimal_support(V,M,X,p); ps=pin_structure(V,A,p)
    pins=ps[0] if isinstance(ps,tuple) else ps['pins']
    ev=events(V,A,p); T=set(ev); U={t for t in T if t not in pins}
    D={i:{((v-a)*inv(w,p))%p for v in V} for i,(w,a) in enumerate(A)}
    print(f"p={p} V={V} A={A} |T'|={len(T)} n={len(V)} r={len(A)} |U|={len(U)} pins={ {t:sorted(s) for t,s in pins.items()} }")
    print("   D_Y :",D, " U ⊇ ∪D ?", set().union(*D.values())<=U)
