"""M134 check 2 (sympy, symbolic): the vector identities behind M26 Lemma P1 / M35 Sec. 0 and M26 Lemma 1G,
for ARBITRARY smooth fields B, w (functions of x, y, z):

 (I1) [w, B] = grad(w.B) + (curl B) x w - 2 S_w B,                          ([w, B] := (w.grad) B - (B.grad) w)
 (I2) Lap(w.B) = J.curl w - w.curl J + w(div B) - B(div w) + 2 div(S_w B),   (J := curl B)
 (I3) curl(B x u) = [u, B] + B div u - u div B,
 (I4) (B.grad) B = grad(F/2) + (curl B) x B,      F = |B|^2,
 (I5) u(F) = 2 S_u(B, B) + 2 B.[u, B].
"""
import sympy as sp

X = sp.symbols('x y z', real=True)
B = sp.Matrix([sp.Function('B%d' % i, real=True)(*X) for i in range(3)])
w = sp.Matrix([sp.Function('w%d' % i, real=True)(*X) for i in range(3)])
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in X])
div = lambda V: sum(sp.diff(V[i], X[i]) for i in range(3))
curl = lambda V: sp.Matrix([sp.diff(V[2], X[1]) - sp.diff(V[1], X[2]), sp.diff(V[0], X[2]) - sp.diff(V[2], X[0]),
                            sp.diff(V[1], X[0]) - sp.diff(V[0], X[1])])
D = lambda V: sp.Matrix(3, 3, lambda i, j: sp.diff(V[i], X[j]))          # (D V)_{ij} = d_j V_i
dirder = lambda a, V: D(V) * a                                           # (a.grad) V
S = lambda V: (D(V) + D(V).T) / 2
lap = lambda f: sum(sp.diff(f, v, 2) for v in X)
br = lambda a, b: dirder(a, b) - dirder(b, a)                             # [a, b] = (a.grad) b - (b.grad) a
J = curl(B)
F = B.dot(B)
checks = {
    '(I1)': br(w, B) - (grad(w.dot(B)) + J.cross(w) - 2 * S(w) * B),
    '(I2)': sp.Matrix([lap(w.dot(B)) - (J.dot(curl(w)) - w.dot(curl(J)) + w.dot(grad(div(B))) - B.dot(grad(div(w)))
                                         + 2 * div(S(w) * B))]),
    '(I3)': curl(B.cross(w)) - (br(w, B) + B * div(w) - w * div(B)),
    '(I4)': dirder(B, B) - (grad(F / 2) + J.cross(B)),
    '(I5)': sp.Matrix([w.dot(grad(F)) - (2 * (B.T * S(w) * B)[0] + 2 * B.dot(br(w, B)))]),
}
ok = True
for k, e in checks.items():
    good = all(sp.expand(c) == 0 for c in e)
    ok &= good
    print(k, 'OK' if good else 'FAIL')
print('IDENTITIES:', 'ALL OK' if ok else 'FAILED')
raise SystemExit(0 if ok else 3)
