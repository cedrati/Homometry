# Checks for note 33: Lemma 1, the theorem on random sets that lean, the formula for s = 2, and examples below 1.
import random, math
from fractions import Fraction as F
from itertools import combinations, permutations
random.seed(7)
V = lambda w: (w[0]-w[1])*(w[1]-w[2])*(w[2]-w[0])
L = lambda w: (2*w[0]-w[1]-w[2])*(2*w[1]-w[2]-w[0])*(2*w[2]-w[0]-w[1])
EVEN = [(0,1,2),(1,2,0),(2,0,1)]; ODD = [(1,0,2),(0,2,1),(2,1,0)]
for _ in range(20000):
    u = [random.randint(-30,30) for _ in range(3)]; v = [random.randint(-30,30) for _ in range(3)]; x = random.randint(-99,99)
    X = [V([u[i]+v[o[i]] for i in range(3)]) for o in EVEN]; Y = [V([u[i]-v[o[i]] for i in range(3)]) for o in ODD]
    assert math.prod(x-t for t in X)-math.prod(x-t for t in Y) == L(u)*L(v)*x
print('Lemma 1: 20000 exact tests')
def total(S, s): return sum(((b-a)*(c-b)*(c-a))**s for a,b,c in combinations(sorted(S),3))
def leaning():
    S = [0]
    for _ in range(random.choice([2,2,3,4])): S.append(S[-1]+max(random.randint(1,4), S[-1]+random.randint(0,3)))
    return S
wrong = dict.fromkeys([1,2,3,1.1,1.5,2.5,0.7,-3], 0); n = 0
while n < 4000:
    P, Q, side = leaning(), leaning(), random.choice([1,-1]); Q = [side*q for q in Q]
    A = {p+q for p in P for q in Q}; B = {p-q for p in P for q in Q}
    if len(A) < len(P)*len(Q) or len(B) < len(P)*len(Q): continue
    n += 1
    for s in wrong:
        a, b = total(A,s), total(B,s); tol = 0 if isinstance(s,int) and s > 0 else 1e-9*(a+b)
        if (a-b)*side > tol: wrong[s] += 1
print('theorem:', n, 'pairs, wrong winners for each power:', wrong)
for _ in range(300):
    P = random.sample(range(-20,20), random.randint(2,5)); Q = random.sample(range(-20,20), random.randint(2,5))
    K = lambda S: len(S)**2*sum((x-F(sum(S),len(S)))**3 for x in S)
    assert total([p+q for p in P for q in Q],2)-total([p-q for p in P for q in Q],2) == -4*K(P)*K(Q)
print('formula for s = 2: 300 exact tests')
# The differences are tiny: exact fractions for s = -3, 60 digits for the others.
from decimal import Decimal, getcontext
getcontext().prec = 60
def fine(S, s):
    p = [(b-a)*(c-b)*(c-a) for a,b,c in combinations(sorted(S),3)]
    return sum(F(1, x**3) for x in p) if s == '-3' else sum((Decimal(s)*Decimal(x).ln()).exp() for x in p)
P, Q = (0,1000,2001), (0,1,5); A = [p+q for p in P for q in Q]; B = [p-q for p in P for q in Q]
print('P =', P, 'Q =', Q, 'winner:', {s: 'A' if fine(A,s) > fine(B,s) else 'B' for s in ('-3','0.5','0.999','1.001','2')})
