# The seven numbers p of each twin of the family: products, order, partial products. Needs SymPy.
from sympy import symbols,expand,prod,Poly,factor
import math
n=symbols('n')
A=[56,56,2*(n-4)*(n-2),2*(n+2)*(n+4),4*(n-5)*(n-1),4*(n-2)*(n+2),4*(n+1)*(n+5)]
B=[16,128,(n-2)*(n-1),(n+1)*(n+2),7*(n-5)*(n+2),7*(n-2)*(n+5),8*(n-4)*(n+4)]
tA=[(1,7),(1,7),(2,n-4),(2,n+2),(4,n-5),(4,n-2),(4,n+1)];tB=[(2,2),(4,4),(1,n-2),(1,n+1),(7,n-5),(7,n-2),(8,n-4)]
print('numbers p correct',all(expand(a*b*(a+b)-p)==0 for (a,b),p in zip(tA+tB,A+B)))
print('same total product',expand(prod(A)-prod(B))==0)
for k in range(1,7):
    q=factor(prod(A[:k])-prod(B[:k]));P=Poly(expand(prod(A[:k])-prod(B[:k])),n)
    print(k,q,'largest real root',max([r.evalf() for r in P.real_roots()] or [0]) if P.degree()>0 else '-')
# the list of A is in increasing order from n = 18; n = 10 to 17 one by one
for a,b in zip(A[1:],A[2:]):
    P=Poly(expand(b-a),n);print('order: largest root',max(float(r) for r in P.real_roots()),P.LC()>0)
p=lambda t:t[0]*t[1]*(t[0]+t[1])
for N in range(10,18):
    a=sorted(int(x.subs(n,N)) if hasattr(x,'subs') else x for x in A);b=sorted(int(x.subs(n,N)) if hasattr(x,'subs') else x for x in B)
    assert all(math.prod(a[:k])>=math.prod(b[:k]) for k in range(1,8)) and math.prod(a)==math.prod(b)
print('n=10..17 ok')
