from sympy import symbols,gcd,factor_list,Poly,expand
x,y=symbols('x y')
R=[(0,4),(1,3),(3,10),(6,7),(7,9)];B=[(0,7),(1,9),(3,4),(3,7),(6,10)]
# rules
from collections import Counter
deg=Counter(v for e in R for v in e);deg.subtract(v for e in B for v in e);assert not any(deg.values())
for f in(lambda i,j:[i+j],lambda i,j:[2*i-j,2*j-i]):
  c=Counter(v for e in R+B for v in f(*e));assert all(v%2==0 for v in c.values())
sr=Counter(abs(i-j) for i,j in R)+Counter([4,4,8]);sb=Counter(abs(i-j) for i,j in B)+Counter([2,2,4]);print('sides',sorted(sr.elements()),sorted(sb.elements()),sr==sb)
g=sum(x**i*y**j+x**j*y**i for i,j in R)-sum(x**i*y**j+x**j*y**i for i,j in B)
def tri(p,q):# all orders and both directions of a triple with gaps p,q, z=1/(xy), shifted to a polynomial
  T=Counter()
  from itertools import permutations
  for s in(1,-1):
    for a,b,c in permutations((0,p,p+q)):T[(s*(a-c),s*(b-c))]+=1
  return T
C=tri(4,4);C.subtract(tri(2,2));m=20
c=expand(sum(v*x**(i+m)*y**(j+m) for (i,j),v in C.items()))
print('long part  :',[ (f,k) for f,k in factor_list(g)[1]])
print('short part :',factor_list(c)[0],[ (f,k) for f,k in factor_list(c)[1] if f not in(x,y)])
print('gcd        :',gcd(g,c))
