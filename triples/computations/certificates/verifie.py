"""Verificateur independant. N'importe aucun generateur, ne resout aucun systeme, n'utilise que des entiers.
Il relit deux certificats differents et controle chaque branche par additions et multiplications.
  python3 verifie.py            controle les fichiers
  python3 verifie.py mutations  controle aussi que des certificats falsifies sont rejetes"""
import json,sys,random,copy
from itertools import combinations,permutations,product
class Rejet(Exception):pass
def exige(c,msg):
    if not c:raise Rejet(msg)
def entier(x):exige(type(x) is int,"entier attendu");return x
def unite(i,w):return [int(k==i) for k in range(w)]
def som(a,b,s=1):return [x+s*y for x,y in zip(a,b)]
def comb(l,E,w):
    exige(len(l)==len(E),"longueur");r=[0]*w
    for c,e in zip(l,E):
        entier(c);r=[x+c*y for x,y in zip(r,e)]
    return r
def egal0(E,pr,f,w): # les equations E entrainent f=0
    k,l=pr;exige(entier(k)!=0,"k nul");exige(comb(l,E,w)==[k*x for x in f],"egalite non prouvee")
# ---------- certificat 1 : classes de systemes, inconnues = 6 ecarts de A ----------
def classes(d):
    m=d['m'];w=2*m;cot=[]
    for i in range(m):a,b=unite(2*i,w),unite(2*i+1,w);cot+=[a,b,som(a,b)]
    cpt={'I':0,'T':0,'S':0}
    def noeud(t,E,F,V):
        cpt[t[0]]+=1
        if t[0]=='I':   # une somme a coefficients >0 de longueurs est nulle : impossible
            exige(len(t[1])>0 and all(entier(c)>0 for _,c in t[1]),"signe");exige(all(0<=entier(j)<len(F) for j,_ in t[1]),"indices");r=comb(t[2],E,w)
            for j,c in t[1]:r=som(r,F[j],c)
            exige(not any(r),"combinaison non nulle")
        elif t[0]=='T': # un triplet de A egale un triplet de B
            _,i,j,s,c=t;exige(0<=i<m<=j<2*m and s in(0,1),"indices")
            for e in(0,1):egal0(E,c[e],som(F[2*i+e],F[2*j+(e^s)],-1),w)
        else:           # valeur de rang impair : nulle, ou egale au signe pres a une valeur hors du groupe
            exige(t[0]=='S',"type");_,i0,grp,cl,nul,kids=t;vu=[i0]
            for i,s,pr in grp:exige(s in(1,-1),"signe");egal0(E,pr,som(V[i],V[i0],-s),w);vu.append(i)
            exige(len(vu)%2==1,"groupe pair");att=set()
            for h,L in cl:
                vu.append(h);att|={(h,1),(h,-1)}
                for i,s,pr in L:exige(s in(1,-1),"signe");egal0(E,pr,som(V[i],V[h],-s),w);vu.append(i)
            for i,pr in nul:egal0(E,pr,V[i],w);vu.append(i)
            exige(sorted(vu)==list(range(len(V))),"valeur oubliee")
            zero=0
            for k in kids:
                if k[0]=='0':zero+=1;noeud(k[1],E+[V[i0]],F,V)
                else:exige((k[0],k[1]) in att,"enfant");att.discard((k[0],k[1]));noeud(k[2],E+[som(V[i0],V[k[0]],-k[1])],F,V)
            exige(zero==1 and not att,"branche manquante")
    connues=set()
    for z,t in d['classes']:
        exige(sorted(x for y in z for x in y)==list(range(3*m)),"systeme")
        F=[cot[3*i+j] for i in range(m) for j in(0,1)]+[cot[x] for y in z for x in y[1:]]
        E=[som(som(cot[y[0]],cot[y[1]],-1),cot[y[2]],-1) for y in z];V=[]
        for i in range(2*m):a,b=F[2*i],F[2*i+1];V+=[som(som(a,a),b),som(a,som(b,b)),som(a,b,-1)]
        noeud(t,E,F,V);connues.add(frozenset((y[0],frozenset(y[1:])) for y in z))
    # exhaustivite : tout systeme se ramene a une classe certifiee par une symetrie de A
    sym=[]
    for pm in permutations(range(m)):
        for sw in product((0,1),repeat=m):sym.append([3*pm[x//3]+((x%3)^sw[x//3] if x%3<2 else 2) for x in range(3*m)])
    tous=set()
    def rep(reste,cur):
        if not reste:tous.add(frozenset(cur));return
        a=min(reste)
        for b,c in combinations(sorted(reste-{a}),2):
            for g,x,y in((a,b,c),(b,a,c),(c,a,b)):rep(reste-{a,b,c},cur+[(g,frozenset((x,y)))])
    rep(frozenset(range(3*m)),[])
    for z in tous:exige(any(frozenset((g[a],frozenset(g[x] for x in p)) for a,p in z) in connues for g in sym),"systeme non couvert")
    return len(tous),len(connues),cpt
# ---------- certificat 2 : 12 longueurs, triplets ranges, autre arbre ----------
def ordonne(t,m):
    w=4*m;p=[unite(2*i,w) for i in range(2*m)];q=[unite(2*i+1,w) for i in range(2*m)];S=[som(a,b) for a,b in zip(p,q)]
    c=[x for i in range(2*m) for x in(p[i],q[i],S[i])];SA,SB=c[:3*m],c[3*m:]
    V=[x for i in range(2*m) for x in(som(S[i],p[i]),som(S[i],q[i]),som(q[i],p[i],-1))]
    N=[som(q[i],p[i],-1) for i in range(2*m)]+[som(S[i],S[i+1],-1) for i in range(2*m-1) if i!=m-1] # >=0
    d=[0]*w
    for i in range(m):d=som(d,som(S[i],S[m+i],-1))
    cpt={}
    def grp(E,G,f,X):
        idx=[entier(g[0]) for g in G];exige(len(set(idx))==len(idx) and all(0<=i<len(X) for i in idx),"indices")
        for i,k,l in G:egal0(E,(k,l),som(f,X[i],-1),w)
        return idx
    def noeud(t,E):
        cpt[t[0]]=cpt.get(t[0],0)+1
        if t[0]=='inf':
            _,l,mu,nu=t;exige(all(entier(x)>=0 for x in mu+nu) and any(nu),"signe")
            exige(not any(som(som(comb(l,E,w),comb(mu,N,w)),comb(nu,p,w))),"combinaison non nulle")
        elif t[0]=='com':
            _,c,a,b=t;exige(0<=c<2*m*m,"indices");i,j,s=c//2//m,m+c//2%m,c%2;y=(q if s else p)[j],(p if s else q)[j]
            egal0(E,a,som(p[i],y[0],-1),w);egal0(E,b,som(q[i],y[1],-1),w)
        elif t[0]=='side': # une valeur figure plus souvent d'un cote : elle egale un cote de l'autre, hors du groupe
            _,dr,a,GA,GB,K=t;X,Y=(SA,SB) if dr==0 else (SB,SA);f=X[a]
            exige(dr in(0,1) and 0<=entier(a)<3*m,"indices");ga=grp(E,GA,f,X);exige(a in ga,"a hors du groupe")
            exige(len(ga)>len(GB),"pas d'exces");b=grp(E,GB,f,Y);R=[j for j in range(3*m) if j not in b]
            exige(len(R)==len(K),"branche manquante")
            for j,k in zip(R,K):noeud(k,[som(f,Y[j],-1)]+E)
        else:
            exige(t[0]=='par',"type");_,a,G,K=t;exige(0<=entier(a)<6*m,"indices");f=V[a];g=grp(E,G,f,V);exige(a in g and len(g)%2==1,"groupe pair")
            R=[j for j in range(6*m) if j not in g];exige(len(K)==len(R)+1,"branche manquante")
            noeud(K[0],[f]+E)
            for j,k in zip(R,K[1:]):noeud(k,[som(f,V[j],-1)]+E)
    noeud(t,[d,som(S[0],S[m],-1)]);return cpt
if __name__=="__main__":
    D={}
    for m in(2,3):
        D[m]=json.load(open(f'certificat_m{m}.json'));print("certificat 1, m =",m,": systemes, classes, noeuds =",classes(D[m]))
        T=json.load(open(f'arbre_m{m}.json'));print("certificat 2, m =",m,":",ordonne(T,m),"-> ACCEPTE")
    if 'mutations' in sys.argv:
        random.seed(7);d=D[3];rej=acc=0
        def feuilles(o,L):
            for i,x in enumerate(o):
                if isinstance(x,list):feuilles(x,L)
                elif type(x) is int:L.append((o,i))
        L=[];feuilles([c[1] for c in d['classes']],L)
        for _ in range(300):
            o,i=random.choice(L);v=o[i];o[i]=v+random.choice((1,-1,2))
            try:classes(d);acc+=1;print("  accepte malgre mutation :",o,"ancien",v)
            except(Rejet,IndexError,TypeError):rej+=1
            o[i]=v
        d2=copy.deepcopy(d);d2['classes'].pop(100)
        try:classes(d2);print("ERREUR : classe retiree non detectee")
        except Rejet as e:print("classe retiree ->",e)
        print("mutations rejetees",rej,"acceptees",acc)
