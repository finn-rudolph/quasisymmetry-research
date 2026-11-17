"""Independent check of the dictionary between the adapted variables of qexp.py and the field quantities on the symmetry
line (exact rational arithmetic, random data that do NOT solve the equations):
   u := grad F x grad G / W  (so u.grad F = u.grad G = 0, u.B = 1 by construction), B0 = B on the line, b = |B0|,
   e_par = B0/b, e_perp = e_par x e_x.  Tested as Taylor series in x on the line:
   (1) W = 2 k g b^6          (2) b u0.e_perp = +- a       (3) b S_u(e_x, e_perp) = s  [strain identity (E0)]
   (4) (u_y + i u_z) or its conjugate = m on the line (m = (1 - i a)/c_1), hence U = c_1 m'' is u0'' in complex form.
usage: check_dict.py [seed] [L]"""
import sys, random
from fractions import Fraction
import qexp
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
L = int(sys.argv[2]) if len(sys.argv) > 2 else 8
random.seed(seed)
rq = lambda: Fraction(random.randint(-9, 9), random.randint(1, 5))
h0, g0, s0 = rq(), Fraction(random.choice([-3, -2, 2, 3, 5]), random.randint(1, 3)), rq()
E = qexp.QEng(L, str(h0), str(g0), str(s0), verbose=False)
# all adapted variables and all c_m jets become random rational constants
for n in E.names:
    if n not in ('h0', 'g0', 's0', 'zg'):
        E.gen[n] = E.c(rq())
chi, ls = E.chi_at_stage(L)
B = E.grad(chi)
F = E.dot(B, B); gF = E.grad(F); G = E.dot(B, gF); gG = E.grad(G)
N = E.cross(gF, gG); W = E.dot(N, B)
def val(f):
    return 0 if f.is_zero() else Fraction(int(f.coeffs()[0].p), int(f.coeffs()[0].q))
def s_inv(A):
    """1/A for a 3D series with non-zero constant term"""
    a, Na = A
    c0 = val(a[(0, 0, 0)])
    out = {(0, 0, 0): E.c(1 / c0)}
    keys = sorted([(i, j, l) for i in range(Na + 1) for j in range(Na + 1 - i) for l in range(Na + 1 - i - j)], key=sum)
    for k in keys[1:]:
        acc = E.zero
        for k2, v2 in a.items():
            if k2 == (0, 0, 0) or any(x > y for x, y in zip(k2, k)):
                continue
            k1 = tuple(x - y for x, y in zip(k, k2))
            if k1 in out:
                acc = acc + v2 * out[k1]
        v = acc * qexp.Qf(-1 / c0)
        if not v.is_zero():
            out[k] = v
    return (out, Na)
Winv = s_inv(W)
u = [E.s_mul(N[i], Winv) for i in range(3)]
du = [E.grad(u[i]) for i in range(3)]          # du[i][j] = d_j u_i
nx = 2                                           # compare x-orders 0..nx on the line
def axis(A, n=nx):
    return [val(A[0].get((i, 0, 0), E.zero)) for i in range(n + 1)]
def smul(a, b, n=nx):
    return [sum(a[i] * b[d - i] for i in range(d + 1) if i < len(a) and d - i < len(b)) for d in range(n + 1)]
def sinv(a, n=nx):
    b = [1 / a[0]]
    for m in range(1, n + 1):
        b.append(-sum(a[j] * b[m - j] for j in range(1, m + 1) if j < len(a)) / a[0])
    return b
By, Bz = axis(B[1]), axis(B[2])
c1r, c1i = [val(v) for v in ls['c1'][0][:nx + 1]], [val(v) for v in ls['c1'][1][:nx + 1]]
ok = True
def report(name, lhs, rhs):
    global ok
    good = all(x == y for x, y in zip(lhs, rhs))
    ok = ok and good
    print('%-46s %s   %s' % (name, 'OK' if good else 'FAIL', '' if good else (lhs, rhs)))
report('B_y = Re c_1 on the line', By, c1r)
report('B_z = -Im c_1 on the line', Bz, [-v for v in c1i])
b2 = [x + y for x, y in zip(smul(By, By), smul(Bz, Bz))]
k = [val(v) for v in ls['k'][:nx + 1]]; a = [val(v) for v in ls['a'][:nx + 1]] + [0] * 3
g = [val(v) for v in ls['g'][:nx + 1]]; s = [val(v) for v in ls['s'][:nx + 1]]
b6 = smul(smul(b2, b2), b2)
report('(1) W = 2 k g b^6', axis(W), [2 * v for v in smul(smul(k, g), b6)])
ux, uy, uz = axis(u[0]), axis(u[1]), axis(u[2])
report('u_x = 0 on the line', ux, [0] * (nx + 1))
# b u0.e_perp = (u_y B_z - u_z B_y) [e_perp = (0, B_z, -B_y)/b]
at = [x - y for x, y in zip(smul(uy, Bz), smul(uz, By))]
sign = 1 if at[:nx + 1] == a[:nx + 1] else -1
report('(2) b u0.e_perp = %s a' % ('+' if sign == 1 else '-'), at, [sign * v for v in a[:nx + 1]])
# strain S(e_x, e_perp) = (1/2)(d_x u_perp + d_perp u_x), u_perp = u.e_perp; on the line e_perp depends on x only through B0
# b S(e_x, e_perp) = (1/2) [ (d_x u_y) B_z - (d_x u_z) B_y + B_z d_y u_x - B_y d_z u_x ]
t = [x - y + z - w for x, y, z, w in zip(smul(axis(du[1][0]), Bz), smul(axis(du[2][0]), By), smul(Bz, axis(du[0][1])), smul(By, axis(du[0][2])))]
st = [Fraction(1, 2) * v for v in t]
report('(3) b S_u(e_x, e_perp) = %s s' % ('+' if st == s else ('-' if st == [-v for v in s] else '?')), st, s if st == s else [-v for v in s])
# (4) m = (1 - i a)/c_1 against u_y - i u_z and u_y + i u_z
den = sinv([x + y for x, y in zip(smul(c1r, c1r), smul(c1i, c1i))])
# (1 - i a)(c1r - i c1i)/|c1|^2 : real part (c1r - a c1i)/|c1|^2, imaginary part (-c1i - a c1r)/|c1|^2
mr = smul([x - y for x, y in zip(c1r, smul(a, c1i))], den)
mi = smul([-x - y for x, y in zip(c1i, smul(a, c1r))], den)
if sign == -1:
    mr = smul([x + y for x, y in zip(c1r, smul(a, c1i))], den)
    mi = smul([-x + y for x, y in zip(c1i, smul(a, c1r))], den)
if (uy, uz) == (mr, mi):
    report('(4) u_y + i u_z = (1 - i a~)/c_1, a~ = %s a' % ('+' if sign == 1 else '-'), uy + uz, mr + mi)
elif (uy, [-v for v in uz]) == (mr, mi):
    report('(4) u_y - i u_z = (1 - i a~)/c_1, a~ = %s a' % ('+' if sign == 1 else '-'), uy + [-v for v in uz], mr + mi)
else:
    report('(4) u_y +- i u_z = (1 -+ i a)/c_1', uy + uz, mr + mi)
mre = [val(E.c(1))] + [0] * nx
print('parameters (h0, g0, s0) = (%s, %s, %s); L = %d; x-orders 0..%d compared;  %s' % (h0, g0, s0, L, nx, 'ALL OK' if ok else 'SOME FAIL'))
