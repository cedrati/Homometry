# Two- and three-body energies of the family with seven triples, for argon (in kelvin).
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import math
Eh=4.3597447222e-18;a0=5.29177210903e-11;kB=1.380649e-23
C9=518.3*Eh*a0**9
fam=lambda n:([0,1,*range(3,n-3),n-1,n,n+1,n+5],[0,1,5,6,7,*range(9,n+3),n+5])
g=lambda a,b:F(1,(a*b*(a+b))**3)
def S(X):
    return sum((g(b-a,c-b) for a,b,c in combinations(X,3)),F(0))
# the general formula with cosines: equilateral triangle 11/8, aligned -2
def atm(p):
    r=[math.dist(p[1],p[2]),math.dist(p[0],p[2]),math.dist(p[0],p[1])]
    c=[(r[1]**2+r[2]**2-r[0]**2)/(2*r[1]*r[2]),(r[0]**2+r[2]**2-r[1]**2)/(2*r[0]*r[2]),(r[0]**2+r[1]**2-r[2]**2)/(2*r[0]*r[1])]
    return (1+3*c[0]*c[1]*c[2])/(r[0]*r[1]*r[2])**3
print('checks',atm([(0,0),(1,0),(.5,3**.5/2)]),atm([(0,0),(1,0),(3,0)])*(1*2*3)**3)
D=lambda X:Counter(b-a for a,b in combinations(X,2))
for d in(3.76,):
    u=C9/(d*1e-10)**9/kB;print('d',d,'C9/d^9 =',u,'K')
    for n in(10,11,12,13,20,50,100):
        A,B=map(sorted,fam(n));assert len(set(A))==n==len(set(B)) and D(A)==D(B)
        sa,sb=S(A),S(B);ea,eb=-2*u*float(sa),-2*u*float(sb);diff=-2*u*float(sa-sb)
        ep=sum(143.2*((1/r)**12-2*(1/r)**6)*c for r,c in D(A).items())
        a,b=(Counter(tuple(sorted((y-x,z-y))) for x,y,z in combinations(X,3)) for X in(A,B))
        mx=2*u*max(float(g(*t)) for t in (a-b)|(b-a))
        print(n,'E2 %.4f K'%ep,'E3(A) %.6f E3(B) %.6f'%(ea,eb),'E3A-E3B %.6e K'%diff,'relative to pairs %.2e'%(diff/ep),'bound 14 eps %.4e'%(14*mx),'relative to E3 %.2e'%(diff/ea))
    A,B=fam(10);a,b=(Counter(tuple(sorted((y-x,z-y))) for x,y,z in combinations(sorted(X),3)) for X in(A,B))
    for nm,w,s in(('A',a-b,1),('B',b-a,-1)):
        for t,c in w.items():print(nm,t,c,'%.3e K'%(-2*u*c*float(g(*t))))
    lim=2*g(1,7)-g(2,2)-g(4,4);print('limit for large n',-2*u*float(lim))
