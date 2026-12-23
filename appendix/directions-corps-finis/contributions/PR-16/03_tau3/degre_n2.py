# Contrôle du lemme de degré (n = 2) : dans L_W, chaque droite est « bonne » avec au plus 3 autres (p ≥ 5).
import itertools
for p in (5,7,11,13,17,19,23,29,31):
    inv=lambda x:pow(x%p,p-2,p); worst=0
    for W in itertools.combinations(range(p),3):
        L=[(x,y) for x in W for y in W if x!=y]          # Y(x)=0, Y(y)=1 : pente 1/(y-x), Y(t)=(t-x)/(y-x)
        f=lambda d,t:((t-d[0])*inv(d[1]-d[0]))%p
        for A in L:
            deg=0
            for B in L:
                if A==B: continue
                sA,sB=inv(A[1]-A[0]),inv(B[1]-B[0])
                if sA==sB: deg+=1; continue
                if any(f(A,t)==f(B,t) for t in W): deg+=1
            worst=max(worst,deg)
    print(p,"degré bon max =",worst)
