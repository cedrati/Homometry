# Falsifications ciblees. Une falsification acceptee n'est inoffensive que si elle laisse une preuve valable : on les affiche toutes.
import json,random,collections
from verifie import classes,ordonne,Rejet
random.seed(11)
D=json.load(open('certificat_m3.json'));T=json.load(open('arbre_m3.json'))
def essai(chk,appl,ret,nom,res,det):
    appl()
    try:chk();res[nom][1]+=1;det.append(nom)
    except(Rejet,IndexError,TypeError,ValueError,KeyError):res[nom][0]+=1
    finally:ret()
def nds(t,g,par=None):
    g.append(t)
    ks=[k[-1] for k in t[5]] if t[0]=='S' else t[-1] if t[0] in('side','par') else []
    for k in ks:nds(k,g)
    return g
def setter(o,i,v):
    old=o[i];return (lambda:o.__setitem__(i,v)),(lambda:o.__setitem__(i,old))
def nz(L):return [i for i,x in enumerate(L) if x]
for nom,N,chk,rep in(("certificat 1",[n for c in D['classes'] for n in nds(c[1],[])],lambda:classes(D),40),("certificat 2",nds(T,[]),lambda:ordonne(T,3),12)):
    by=collections.defaultdict(list);res=collections.defaultdict(lambda:[0,0]);det=[]
    for n in N:by[n[0]].append(n)
    I,Tc=('I','T') if 'I' in by else ('inf','com')
    for _ in range(rep):
        n=random.choice(by[I])
        if I=='I':
            o=random.choice(n[1]);essai(chk,*setter(o,1,-o[1]),"signe d'un coefficient positif",res,det);essai(chk,*setter(o,1,o[1]+1),"coefficient de feuille",res,det);essai(chk,*setter(o,0,(o[0]+1)%12),"longueur remplacee",res,det)
            essai(chk,*setter(n,1,[]),"feuille videe",res,det)
        else:
            i=random.choice(nz(n[3]));essai(chk,*setter(n[3],i,-n[3][i]),"signe d'un coefficient positif",res,det);essai(chk,*setter(n[3],i,n[3][i]+1),"coefficient de feuille",res,det)
            essai(chk,*setter(n,3,[0]*6),"feuille videe",res,det);essai(chk,*setter(n,3,n[3][1:]+n[3][:1]),"longueurs permutees",res,det) if len(set(n[3]))>1 else 0
        n=random.choice(by[Tc])
        if Tc=='T':
            essai(chk,*setter(n,1,(n[1]+1)%3),"autre triplet",res,det);p=n[4][0]
        else:essai(chk,*setter(n,1,(n[1]+2)%18),"autre triplet",res,det);p=n[2]
        essai(chk,*setter(p,0,0),"egalite avec multiplicateur nul",res,det)
        S=random.choice(by['S'] if 'S' in by else by['side']+by['par']);K=S[-1]
        i=random.randrange(len(K));essai(chk,*setter(S,len(S)-1,K[:i]+K[i+1:]),"branche supprimee",res,det)
        j=(i+1)%len(K);K2=K[:];K2[i],K2[j]=K2[j],K2[i]
        if I=='inf' and K[i]!=K[j]:essai(chk,*setter(S,len(S)-1,K2),"branches permutees",res,det)
        if I=='I' and K[i][0]!='0':essai(chk,*setter(K[i],1,-K[i][1]),"signe d'une branche",res,det)
        if I=='inf':
            S=random.choice(by['side']);essai(chk,*setter(S,2,-1),"indice negatif",res,det);essai(chk,*setter(S,2,next(x for x in range(9) if x not in [g[0] for g in S[3]])),"a hors du groupe",res,det)
            g=S[3][0];essai(chk,*setter(g,0,(g[0]+1)%9),"indice du groupe",res,det)
            S=random.choice(by['par']);essai(chk,*setter(S,2,S[2]+[S[2][0]]),"groupe rendu pair par doublon",res,det)
    print(nom)
    for k,(r,a) in res.items():print(f"   {k:38s} rejetees {r:3d}  acceptees {a}")
