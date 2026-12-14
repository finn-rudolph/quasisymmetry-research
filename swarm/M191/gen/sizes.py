"""M191: size of the direct expansion of the first factor in three representations (sympy, exact).

R1: entries beta, a, B, J and row (x, z) as atoms.
R2: R1 with the row L_f of X155 (18): x = -4(p beta + m a B), z = -4(p a + m J), p = f B Shat.
R3: R2 with the polynomial definitions of X155 §1 expanded:
    beta = k - eta zz, a = A chi, J = beta (1+eta), f = c (1+eta); atoms k eta zz A chi B c Shat m.
"""
import time
import sympy as sp

beta, a, B, J, x, z, f, S, m = sp.symbols('beta a B J x z f Shat m')
k, eta, zz, A, chi, c = sp.symbols('k eta zz A chi c')

def first_factor(beta, a, B, J, x, z):
    M = sp.Matrix([[0, beta, a, 0], [0, 0, 0, 1], [B, 0, 0, 0], [0, a*B, J, 0]])
    r = sp.Matrix([[0, x, z, 0]])
    rows = []
    for j in range(7):
        if j >= 3:
            rows.append(r)
        r = (r*M).applyfunc(sp.expand)
    return sp.expand(sp.Matrix.vstack(*rows).det(method='berkowitz'))

def report(name, e, gens):
    P = sp.Poly(e, *gens)
    print("%s: %d terms, total degree %d, max |coeff| %d, max bits %d" % (
        name, len(P.terms()), P.total_degree(), max(abs(cf) for cf in P.coeffs()),
        max(abs(int(cf)).bit_length() for cf in P.coeffs())))

t = time.time()
report("R1", first_factor(beta, a, B, J, x, z), (beta, a, B, J, x, z))
p = f*B*S
report("R2", first_factor(beta, a, B, J, -4*(p*beta + m*a*B), -4*(p*a + m*J)), (beta, a, B, J, f, S, m))
b1 = k - eta*zz; a1 = A*chi; J1 = b1*(1 + eta); f1 = c*(1 + eta); p1 = f1*B*S
e3 = first_factor(b1, a1, B, J1, -4*(p1*b1 + m*a1*B), -4*(p1*a1 + m*J1))
report("R3", e3, (k, eta, zz, A, chi, B, c, S, m))
D1 = b1*J1 - a1**2*B
assert sp.expand(e3 + 256*B**6*D1**5*(b1*B*f1**2*S**2 - J1*m**2)**2) == 0
print("closed form holds in R3 (%.1f s)" % (time.time() - t))
