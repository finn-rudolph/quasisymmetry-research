"""M134 check 1 (sympy, symbolic, independent of M35's code): the complex transcription used by M35's engine.

For ARBITRARY smooth fields B = (B_x, B_y, B_z), psi and profile values P, l (functions of x, y, z), with
w = y + i z, d_w = (d_y - i d_z)/2, d_wb = (d_y + i d_z)/2, beta = B_y + i B_z, bx = B_x, we check the identities
that `swarm/M35/pline.py` (docstring and LineSystem.eqs) uses:

  J_x = 2 Im(beta_w),  J_c := J_y + i J_z = i (beta_x - 2 bx_wb),  (grad psi x B)_x = 2 Im(psi_w beta),
  (grad psi x B)_c = i (psi_x beta - 2 bx psi_wb),  div B = bx_x + 2 Re(beta_w),  B.grad psi = bx psi_x + 2 Re(beta psi_w),
  i [F J_x + P (Fu)_x + l F bx] = F (beta_w - conj) + P (i bx + psi_w beta - conj) + i l F bx,
  F J_c + P (Fu)_c + l F beta  (the C equation, with (Fu)_c = beta + i (psi_x beta - 2 bx psi_wb)),
  (F u).grad F = (Fu)_x F_x + (Fu)_c F_w + conj((Fu)_c) F_wb,   (Fu)_x = bx + 2 Im(psi_w beta),

where F u := B + grad psi x B and F = |B|^2. Here 'conj' is the complex conjugate of the function (P, l, F real).
Every identity is checked as an exact symbolic identity in the derivatives of undetermined functions.
"""
import sympy as sp

x, y, z = sp.symbols('x y z', real=True)
Bx, By, Bz, psi, P, l = [sp.Function(n, real=True)(x, y, z) for n in ('Bx', 'By', 'Bz', 'psi', 'P', 'l')]
I = sp.I


def dw(f):
    return (sp.diff(f, y) - I * sp.diff(f, z)) / 2


def dwb(f):
    return (sp.diff(f, y) + I * sp.diff(f, z)) / 2


def conj(f):
    # all functions are real: complex conjugation is I -> -I
    return sp.expand(f).subs(I, -I)


def Re(f):
    return (f + conj(f)) / 2


def Im(f):
    return (f - conj(f)) / (2 * I)


def zero(e):
    e = sp.expand(e)
    return sp.simplify(e) == 0


B = sp.Matrix([Bx, By, Bz])
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in (x, y, z)])
curl = lambda V: sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z), sp.diff(V[0], z) - sp.diff(V[2], x),
                            sp.diff(V[1], x) - sp.diff(V[0], y)])
J = curl(B)
gp = grad(psi)
gpxB = gp.cross(B)
F = Bx ** 2 + By ** 2 + Bz ** 2
beta = By + I * Bz
bx = Bx
Fu = B + gpxB
checks = {
    'J_x = 2 Im(beta_w)': J[0] - 2 * Im(dw(beta)),
    'J_c = i (beta_x - 2 bx_wb)': (J[1] + I * J[2]) - I * (sp.diff(beta, x) - 2 * dwb(bx)),
    '(grad psi x B)_x = 2 Im(psi_w beta)': gpxB[0] - 2 * Im(dw(psi) * beta),
    '(grad psi x B)_c = i (psi_x beta - 2 bx psi_wb)': (gpxB[1] + I * gpxB[2]) - I * (sp.diff(psi, x) * beta - 2 * bx * dwb(psi)),
    'div B = bx_x + 2 Re(beta_w)': (sp.diff(Bx, x) + sp.diff(By, y) + sp.diff(Bz, z)) - (sp.diff(bx, x) + 2 * Re(dw(beta))),
    'B.grad psi = bx psi_x + 2 Re(beta psi_w)': B.dot(gp) - (bx * sp.diff(psi, x) + 2 * Re(beta * dw(psi))),
}
# the equations of (S) in the engine's polynomial form: X = i * x-component of F curl B + P F u + l F B
Rvec = F * J + P * Fu + l * F * B
Xeng = F * (dw(beta) - conj(dw(beta))) + P * (I * bx + dw(psi) * beta - conj(dw(psi) * beta)) + I * l * F * bx
checks['X = i (F curl B + P Fu + l F B)_x'] = I * Rvec[0] - Xeng
ucn = beta + I * (sp.diff(psi, x) * beta - 2 * bx * dwb(psi))
Jc = I * (sp.diff(beta, x) - 2 * dwb(bx))
Ceng = F * Jc + P * ucn + l * F * beta
checks['C = (F curl B + P Fu + l F B)_y + i (..)_z'] = (Rvec[1] + I * Rvec[2]) - Ceng
checks['(Fu)_c = ucn'] = (Fu[1] + I * Fu[2]) - ucn
uxn = bx - I * (dw(psi) * beta - conj(dw(psi) * beta))      # pline: bx + (pb - pb.conj()).muli().sc(-1)
checks['(Fu)_x = uxn'] = Fu[0] - uxn
Qeng = uxn * sp.diff(F, x) + conj(ucn) * dwb(F) + ucn * dw(F)
checks['(F u).grad F = Qn'] = Fu.dot(grad(F)) - Qeng
# control: a wrong sign must be detected
checks['CONTROL (must FAIL): J_c = i (beta_x + 2 bx_wb)'] = (J[1] + I * J[2]) - I * (sp.diff(beta, x) + 2 * dwb(bx))
ok = True
for name, e in checks.items():
    good = zero(e)
    if name.startswith('CONTROL'):
        good = not good
    ok &= good
    print('%-48s %s' % (name, 'OK' if good else 'FAIL'))
print('TRANSCRIPTION CHECK:', 'ALL OK' if ok else 'FAILED')
raise SystemExit(0 if ok else 3)
