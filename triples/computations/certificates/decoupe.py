import json,sys
sys.argv=['x','3'];exec(open('gen3.py').read().split('def rref')[0])
T=json.load(open('arbre_m3.json'));m=3;LIM=400
f0=ad(S[0],S[3],-1);f1=[sum(S[i][c] for i in range(3))-sum(S[i][c] for i in range(3,6)) for c in range(12)]
out=[]
def kids(t,E):
    if t[0]=='side':
        X,Y=(SA,SB) if t[1]==0 else (SB,SA);b=[g[0] for g in t[4]];fs=[ad(X[t[2]],Y[j],-1) for j in range(9) if j not in b]
    else:g=[x[0] for x in t[2]];fs=[V[t[1]]]+[ad(V[t[1]],V[j],-1) for j in range(18) if j not in g]
    return fs
def cut(t,E,refs):
    if t[0] in('inf','com'):return t,1
    fs=kids(t,E);r=[];n=1
    for f,k in zip(fs,t[-1]):
        loc=[];k2,s=cut(k,[f]+E,loc)
        if s>LIM:
            out.append([[f]+E,k2,loc]);refs.append(len(out)-1);r.append(['ref',len(out)-1]);n+=1
        else:r.append(k2);n+=s;refs+=loc
    return t[:-1]+[r],n
loc=[];t,_=cut(T,[f1,f0],loc);out.append([[f1,f0],t,loc])
# refs globales -> locales
def ren(t,d):
    if t[0]=='ref':return ['ref',d[t[1]]]
    if t[0] in('side','par'):return t[:-1]+[[ren(k,d) for k in t[-1]]]
    return t
out=[[E,ren(t,{r:i for i,r in enumerate(l)}),l] for E,t,l in out]
D=[]
for i in range(3):
    for j in range(3,6):
        for s in(0,1):D.append([p[i],(p,q)[s][j],q[i],(q,p)[s][j]])
json.dump({'SA':SA,'SB':SB,'V':V,'N':N,'P':P,'D':D,'C':out},open('trois.json','w'),separators=(',',':'));print(len(out),"morceaux")
