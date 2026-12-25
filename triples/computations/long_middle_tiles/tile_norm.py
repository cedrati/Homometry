"""Note 24: the size of W_P for the tiles of the long-middle pairs. W_P is defined in note 20, section 3."""
from sympy import symbols, Poly, expand, div, sympify
x,y,t=symbols('x y t')
def W(Pexpr):
    P=Poly(sympify(Pexpr),t); d=P.degree()
    f=lambda u: P.as_expr().subs(t,u)
    E=expand((f(x)*f(y)*f(1/(x*y)) - f(1/x)*f(1/y)*f(x*y))*(x*y)**(2*d))   # polynomial
    D=expand((1-x)*(1-y)*(1-1/(x*y))*(x*y))
    q,r=div(Poly(E,x,y),Poly(D,x,y))
    assert r.is_zero
    return sum(abs(c) for c in q.coeffs())
# tiles found in pairs_middle22.txt, with the smallest number of unmatched triples
tiles=[('y**3 - y**2 + 1', 7), ('y**6 - y**5 + y**3 - y**2 + 1', 10), ('y**6 - y**4 + 1', 12), ('y**5 - y**4 + y**2 - y + 1', 12), ('y**5 - y**3 + 1', 18), ('y**4 - y**3 + 1', 21), ('y**7 - y**6 + y**5 - y**4 + y**2 - y + 1', 22), ('y**8 - y**6 + 1', 24), ('y**7 - y**6 + y**5 - y**4 + 1', 24), ('y**8 - y**7 + y**6 - y**5 + 1', 28), ('y**7 - y**5 + 1', 28), ('y**7 - y**4 + 1', 30)]
for p,m in tiles: print(p.replace('y','t'),'| W_P norm',W(p.replace('y','t')),'| smallest m',m)
