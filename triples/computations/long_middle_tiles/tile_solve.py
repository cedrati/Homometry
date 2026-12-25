"""Note 24, section 6: all tiles b of degree 3 with W_b = +-W_P (exact solution with SymPy)."""
# Degree-3 tiles b = b0 + b1 t + b2 t^2 + b3 t^3 with W_b = +-W_P up to a monomial (note 24, section 6).
from sympy import symbols, expand, Poly, div, solve, factor
x,y,b1,b2=symbols('x y b1 b2')
WP=expand(x**4*y**3+x**3*y**4+x**3*y+x*y**3+x+y)   # x^2 y^2 W_P
for b0 in (1,-1):
  for b3 in (1,-1):
    B=lambda t:b0+b1*t+b2*t**2+b3*t**3
    E=expand((B(x)*B(y)*B(1/(x*y))-B(1/x)*B(1/y)*B(x*y))*(x*y)**3)
    D=expand((1-x)*(1-y)*(x*y-1))
    q,r=div(Poly(E,x,y),Poly(D,x,y)); assert r.is_zero
    W=q.as_expr()*x**0
    # W = c * x^a y^a * W_P/(x^2y^2) : compare with c*WP after matching degrees
    Wp=Poly(expand(W),x,y)
    for c in (1,-1):
      for i in range(-4,5):
        for j in range(-4,5):
          d=expand((Wp.as_expr()-c*WP*x**i*y**j)*x**4*y**4)   # every shift of W_P
          eqs=Poly(d,x,y).coeffs()
          sol=solve(eqs,[b1,b2],dict=True)
          if sol: print('b0',b0,'b3',b3,'c',c,'shift',(i,j),'->',sol)
    print('b0',b0,'b3',b3,'W monomials:',sorted(Wp.monoms())[:3],'...',len(Wp.monoms()))
