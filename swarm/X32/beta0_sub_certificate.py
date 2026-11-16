"""Independent exact characteristic-zero beta=0 sub-stratum certificate.

Run only via swarm/sw run X32 swarm/X32/beta0_sub_certificate.py.
No exported model or jet data are loaded.  M19's original Cart residual
and both forms of its Phi are used with exact SymPy coefficients.
"""
from __future__ import annotations

import time
import numpy as np
import sympy as sp

from validate_controls import ExactRing, Cart, zero_unknowns


class ExpandedRing(ExactRing):
    def mul(self, a, b):
        out = super().mul(a, b)
        return np.array([sp.expand(v) for v in out], dtype=object)


def main():
    started = time.monotonic()
    x, y, z = coords = sp.symbols("x y z")
    W, A, B, A0, C2, D1 = parameters = sp.symbols("W A B A0 C2 D1")
    rational = sp.Rational
    pressure = (x-y*z/2+A0*x**3+A*x*y*y
                +(-W/4+2*B)*x*y*z-W*x*z*z/4)
    magnetic = [
        y/2+(W/4-2*B-rational(1,2))*x*y+(W/2-rational(1,4))*x*z,
        -x/2+(W/8-B-D1/2-rational(1,2))*x*x+B*y*y
        +(-W/4+rational(1,4))*y*z-W*z*z/8,
        1-x+(W/4-rational(7,8))*x*x+(-W/8-rational(1,8))*y*y
        +(-W/4+rational(1,2))*y*z-W*z*z/8,
    ]
    ring = ExpandedRing(4)
    s = Cart(4, p=None, ring=ring)
    s.dt = object
    unknowns = zero_unknowns(s)
    coeffs = [sp.Poly(f, *coords).as_dict() for f in [pressure]+magnetic]
    for i, (name, _, component, mi) in enumerate(s.cols):
        if name == 'p':
            unknowns[i] = coeffs[0].get(ring.mons[mi], sp.Integer(0))
        elif name == 'B':
            unknowns[i] = coeffs[1+component].get(ring.mons[mi], sp.Integer(0))
        elif name == 'c':
            unknowns[i] = {0:sp.Integer(1), 2:C2}.get(mi, sp.Integer(0))
        elif name == 'd':
            unknowns[i] = {1:D1}.get(mi, sp.Integer(0))
    fields = s.fields(unknowns)
    residual = s.residual(unknowns, fields)
    assert all(sp.expand(v) == 0 for v in residual[s.rowlev <= 3])
    G = s.adv(fields['B'], fields['F'])
    assert sp.expand(-2*ring.d(G, 1)[0]-W) == 0
    assert sp.expand(-2*ring.d(G, 2)[0]-W) == 0
    assert sp.diff(pressure, x, y, y).subs({x:0,y:0,z:0}) == 2*A
    assert sp.diff(magnetic[1], y, y).subs({x:0,y:0,z:0}) == 2*B
    print("PASS full original stage3 rows; W=-2*G_y=-2*G_z, A=p_xyy/2, B=(B_y)_yy/2", flush=True)

    parity = lambda m: (m[1]+m[2]) % 2
    cols = [i for i, (name, lev, comp, mi) in enumerate(s.cols)
            if lev == 4 and (name not in ('p','B') or
                parity(ring.mons[mi]) == int(name == 'B' and comp == 0))]
    rows = list(np.flatnonzero(s.rowlev == 4))
    # Derive the entire top matrix from ORIGINAL residual evaluations,
    # with no use of X32's symbol implementation or exported pivots.
    base = zero_unknowns(s)
    for i, (name, lev, comp, mi) in enumerate(s.cols):
        if name == 'p' and ring.mons[mi] == (1,0,0): base[i] = 1
        if name == 'B' and comp == 2 and ring.mons[mi] == (0,0,0): base[i] = 1
        if name == 'c' and mi == 0: base[i] = 1
    base_residual = s.residual(base)
    cols3 = [i for i, (name, lev, comp, mi) in enumerate(s.cols)
             if lev == 3 and (name not in ('p','B') or
                 parity(ring.mons[mi]) == int(name == 'B' and comp == 0))]
    rows3 = list(np.flatnonzero(s.rowlev == 3))
    columns3 = []
    for col in cols3:
        shifted = base.copy()
        shifted[col] += 1
        diff = s.residual(shifted)-base_residual
        columns3.append([sp.expand(diff[row]) for row in rows3])
    matrix3 = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns3))
    assert len(cols3)-matrix3.rank() == 6
    assert sp.Matrix([unknowns[i] for i in cols3]).jacobian(parameters).rank() == 6
    print("PASS complete stage3 affine family: invariant kernel dimension six, six independent physical parameters", flush=True)
    columns = []
    for col in cols:
        shifted = base.copy()
        shifted[col] += 1
        diff = s.residual(shifted)-base_residual
        columns.append([sp.expand(diff[row]) for row in rows])
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    forcing = sp.Matrix([sp.expand(residual[row]) for row in rows])
    solution, free = matrix.gauss_jordan_solve(-forcing)
    for col, value in zip(cols, solution): unknowns[col] = sp.expand(value)
    fields = s.fields(unknowns)
    residual = s.residual(unknowns, fields)
    assert all(sp.expand(v) == 0 for v in residual)
    print(f"PASS full original stage4 rows; affine block {matrix.shape}, free fourth-level directions={len(free)}", flush=True)

    phi = s.phi(unknowns, fields)
    phi_alt = s.phi_alt(unknowns, fields)
    target_monomials = [(0,1,0),(0,0,1)]
    values = [sp.expand(phi[ring.idx[m]]) for m in target_monomials]
    assert all(sp.expand(phi[ring.idx[m]]-phi_alt[ring.idx[m]]) == 0
               for m in [(0,0,0),(1,0,0)]+target_monomials)
    assert sp.expand(phi[0]) == 0
    assert sp.expand(phi[ring.idx[(1,0,0)]]) == 0
    transfer = sp.Matrix([[sp.diff(value, parameter) for parameter in free]
                          for value in values])
    assert not any(entry.free_symbols for entry in transfer)
    left = transfer.T.nullspace()
    assert len(left) == 1, ("unexpected level-four transfer cokernel", transfer, left)
    combination = sp.expand((left[0].T*sp.Matrix(values))[0])
    expected = (W**2-12*W*A+40*W*B+64*B**2-3*W+8*A-32*B+3)
    ratio = sp.cancel(combination/expected)
    assert ratio != 0 and not ratio.free_symbols, (combination, ratio)
    assert sp.expand(combination-ratio*expected) == 0
    print(f"PASS original Phi identity: ({left[0][0]})*Phi_y+({left[0][1]})*Phi_z = ({ratio})*P", flush=True)
    print("P = "+str(expected), flush=True)
    assert sp.expand(expected.subs(W, rational(2,3))
                     -64*(B-rational(1,24))**2-rational(4,3)) == 0
    print("PASS W=2/3: P=64*(B-1/24)^2+4/3 > 0 over R", flush=True)
    print(f"PASS characteristic-zero certificate; elapsed {time.monotonic()-started:.3f}s", flush=True)


if __name__ == '__main__':
    main()
