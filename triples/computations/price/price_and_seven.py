"""Note 25: does the price explain the number of unmatched triples? Numerical, on the 158 pairs of note 24. Answer: no."""
import numpy as np
from sympy import Poly,symbols,gcd,quo,factor_list
y=symbols('y')
def poly(s): return Poly(sum(y**i for i,c in enumerate(s) if c=='1'),y)
rev=lambda p:Poly(p.all_coeffs()[::-1],y)
def rec(p): c=p.all_coeffs();return c==c[::-1] or c==[-a for a in c[::-1]]
def M(p): 
    c=[int(a) for a in p.all_coeffs()]; return abs(c[0])*float(np.prod([max(1,abs(z)) for z in np.roots(c)])) if len(c)>1 else abs(c[0])
def Mn(p): # measure of irreducible factors, safer
    v=1
    for f,e in factor_list(p.as_expr())[1]:
        f=Poly(f,y)
        if not f.is_cyclotomic: v*=M(f)**e
    return v
G=1009; J=np.arange(G); s1,s2=0.37123,0.61871; w=2*np.pi/G
t1=(J+s1)*w; t2=(J+s2)*w; t3=-(J+s1+s2)*w; IDX=(J[:,None]+J[None,:])%G
def tri(c):
    k=np.arange(len(c)); f=lambda t:np.exp(1j*np.outer(t,k))@np.array(c,float); return np.outer(f(t1),f(t2))*f(t3)[IDX]
Dn=np.abs(tri([1,-1]))
rows=[]
for line in open('../long_middle_tiles/pairs_middle22.txt'):
    m,a,b=line.split();m=int(m);A,B=poly(a),poly(b)
    P=min((quo(A,gcd(A,Bo)) for Bo in (B,rev(B))),key=lambda p:p.degree()); Q=quo(A,P)
    c=[int(v) for v in P.all_coeffs()[::-1]]; tb=tri(c)
    MW=np.exp(np.mean(np.log(np.abs(2*tb.imag)+1e-300)-np.log(Dn)))
    fa=tri([int(ch) for ch in a]);fb=tri([int(ch) for ch in b])
    MF=np.exp(np.mean(np.log(np.abs(2*(fa.real-fb.real))+1e-12)))
    rows.append((m,Mn(P),Mn(Q),Mn(A),MW,MF,str(P.as_expr())))
rows.sort()
print('m  M(P) M(Q) M(A)=product | M(W) M(F)')
for r in rows[:22]: print(r[0],*(f'{v:.4f}' for v in r[1:6]),r[6])
R=np.array([r[:6] for r in rows],float)
def rk(v): return np.argsort(np.argsort(v))
for i,n in enumerate(['M(P)','M(Q)','M(A)','M(W)','M(F)'],1): print(n,'min',R[:,i].min().round(4),'rank corr with m',np.corrcoef(rk(R[:,0]),rk(R[:,i]))[0,1].round(2),'rank of family',int((R[:,i]<R[0,i]-1e-6).sum())+1)
