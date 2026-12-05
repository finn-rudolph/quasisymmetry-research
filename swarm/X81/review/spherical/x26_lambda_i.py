"""X81 referee (part S): the lambda = +-i sector at the geometric axis R = 0 (cylinder_screen.md): with leading
horizontal term (a, b) = (A(z), lam A(z)), polynomial ansatz in R through R^3, own cylindrical rows; check that
the equations force A'' = 0 (only horizontal translations/rotations)."""
import sympy as sp
R, z = sp.symbols('R z')
lam = sp.I
N = 4
h = [sp.Function(f'h{i}')(z) for i in range(3)]
Q = [sp.Function(f'Q{i}')(z) for i in range(3)]
t = h[0] + h[1] * R**2 + h[2] * R**4
q = R * (Q[0] + Q[1] * R**2)
A = sp.Function('A')(z)
ac = [A] + [sp.Function(f'a{i}')(z) for i in range(1, N)]
bc = [lam * A] + [sp.Function(f'b{i}')(z) for i in range(1, N)]
cc = [sp.Integer(0)] + [sp.Function(f'c{i}')(z) for i in range(1, N)]
a = sum(ac[i] * R**i for i in range(N)); b = sum(bc[i] * R**i for i in range(N)); c = sum(cc[i] * R**i for i in range(N))
S_RR = sp.diff(a, R); S_pp = (lam * b + a) / R; S_zz = sp.diff(c, z)
S_Rp = ((lam * a - b) / R + sp.diff(b, R)) / 2; S_Rz = (sp.diff(a, z) + sp.diff(c, R)) / 2
S_pz = (sp.diff(b, z) + lam * c / R) / 2
rows = [sp.expand(R * e) for e in (S_RR * t + S_Rp - S_Rz * q, S_Rp * t + S_pp - S_pz * q,
                                    S_Rz * t + S_pz - S_zz * q, S_RR + S_pp + S_zz)]
eqs = []
for k in range(0, N):
    for i, rw in enumerate(rows):
        co = sp.expand(rw.coeff(R, k))
        if co != 0:
            eqs.append(co)
unk = [x for x in ac[1:] + bc[1:] + cc[1:]]
# solve the algebraic equations order by order: treat unknown functions and their derivatives as symbols
print('equations through R^%d:' % (N - 1), len(eqs))
for e in eqs:
    print('  ', sp.simplify(e))
