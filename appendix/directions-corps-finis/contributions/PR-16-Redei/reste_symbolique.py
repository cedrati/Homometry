# Audit A–B : calcul SYMBOLIQUE de R(X,Y) = (X^p − X) mod H(X,Y) dans F_p[Y][X], sans spécialisation préalable.
# Vérifie sur des ensembles aléatoires (graine fixe) :
#  (A1) deg_Y r_j ≤ p − j pour tout j            (A2) r_j(m) = 0 pour toute pente finie m non déterminée
#  (A3) deg_X R ≤ d                              (B1) pour toute direction finie ordinaire q : deg_X R(X,q) = n − 1
#  (A4) commutation : reste de (X^p−X) mod H(X,m) calculé directement = R(X,m), pour tout m ∈ F_p
import random
random.seed(20261217)
def padd(a,b,p):
    n=max(len(a),len(b)); r=[((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(n)]
    while r and r[-1]==0: r.pop()
    return r
def pmul(a,b,p):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    while r and r[-1]==0: r.pop()
    return r
def peval(a,m,p): return sum(c*pow(m,i,p) for i,c in enumerate(a))%p
def run(p,n,trials):
    stats=dict(ens=0,A1=0,A2=0,A3=0,B1=0,A4=0,ordinaires=0)
    for _ in range(trials):
        S=random.sample([(a,b) for a in range(p) for b in range(p)],n)
        # H = prod (X - b + Y a) ; coefficients en X : liste de polynômes en Y
        H=[[1]]  # polynôme en X dont les coefficients sont des polynômes en Y ; H[k] = coeff de X^k
        for (a,b) in S:
            lin=[ padd([(-b)%p],[0,a%p] if a%p else [],p), [1] ]   # (−b + a Y) + X
            new=[[] for _ in range(len(H)+1)]
            for i,c in enumerate(H):
                for j,l in enumerate(lin): new[i+j]=padd(new[i+j],pmul(c,l,p),p)
            H=new
        # réduction de X^p − X modulo H (unitaire de degré n en X)
        F=[[] for _ in range(p+1)]; F[p]=[1]; F[1]=[(-1)%p]
        for m in range(p,n-1,-1):
            c=F[m]
            if not c: continue
            for k in range(n+1): F[m-n+k]=padd(F[m-n+k],pmul(c,[(-x)%p for x in H[k]],p),p)
            # F[m] devient 0 car H[n] = 1
        R=F[:n]
        stats['ens']+=1
        if any(len(R[j])-1>p-j for j in range(n) if R[j]): stats['A1']+=1
        inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
        dirs={}
        for i in range(n):
            for j in range(i+1,n):
                (a1,b1),(a2,b2)=S[i],S[j]
                if a1!=a2: t=((b2-b1)*inv[(a2-a1)%p])%p; dirs[t]=dirs.get(t,0)+1
        d=len(dirs)
        for m in range(p):
            Rm=[peval(R[j],m,p) for j in range(n)]
            if m not in dirs and any(Rm): stats['A2']+=1
            # A4 : division directe dans F_p[X]
            Hm=[peval(H[k],m,p) for k in range(n+1)]
            G=[0]*(p+1); G[p]=1; G[1]=(-1)%p
            for k in range(p,n-1,-1):
                cc=G[k]
                if cc:
                    for t in range(n+1): G[k-n+t]=(G[k-n+t]-cc*Hm[t])%p
            if G[:n]!=Rm: stats['A4']+=1
            if dirs.get(m)==1:
                # direction ordinaire finie m : vérifier aussi qu'aucune valeur n'est triple (ordinaire ⇒ exactement une collision)
                stats['ordinaires']+=1
                degm=max([j for j in range(n) if Rm[j]],default=-1)
                if degm!=n-1: stats['B1']+=1
        degR=max([j for j in range(n) if R[j]],default=-1)
        if degR>d: stats['A3']+=1
    print(f"p={p} n={n} : {stats}  (A1..A4, B1 = nombre d'échecs)")
for p,n,tr in [(5,4,300),(7,4,300),(7,6,300),(11,6,200),(11,8,200),(13,8,150),(13,10,100)]: run(p,n,tr)
