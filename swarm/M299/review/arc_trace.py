"""M299 referee. X151's arc (M277 families.py arc()): K = G/g, G = p^2 + t^2, g = t(t^2 - 4n^2)/(8n),
x = p/2 + n g p/(t G). Is tr M M^T = K(1 + x^2/n^2) + 1/K constant in p?"""
import sympy as sp
p, t, n = sp.symbols("p t n", nonzero=True)
g = t * (t**2 - 4 * n**2) / (8 * n)
G = p**2 + t**2
K = G / g
x = p / 2 + n * g * p / (t * G)
tr = sp.together(K * (1 + x**2 / n**2) + 1 / K)
d = sp.factor(sp.diff(tr, p))
print("d/dp tr MM^T =", d)
print("identically zero:", sp.simplify(d) == 0)
