"""Independent exact audit of the four explicit zero-strain germs.

Only run through swarm/sw run X29. Uses raw Cartesian differentiation,
not X27's jet assembly or the cylindrical guard formulas in the proof.
"""
import json
import time
from pathlib import Path
import sympy as S

start = time.time()
x, y, z = xyz = S.symbols('x y z', real=True)
zero = {x: 0, y: 0, z: 0}
root2 = S.sqrt(2)


def rot_potential(d, ell):
    norm = (1-d*x)**2 + d*d*(y+z)**2/2
    theta = S.atan(d*(y+z)/(root2*(1-d*x)))
    return theta/(d*root2) - (y-z)/2 + ell*(y-z)*S.log(norm)/2


cases = [
    ('C1', z+x*(z-y), S.Matrix([0, 1, 1]), (1, -1, 1, 0, 0), -8),
    ('C2', rot_potential(S.Integer(1), S.Rational(1, 2)),
     S.Matrix([y+z, 1-x, 1-x]), (1, 0, 1, 1, -1), -3),
    ('C3', rot_potential(S.Integer(3), -S.Rational(1, 6)),
     S.Matrix([3*(y+z), 1-3*x, 1-3*x]), (1, 2, 1, 3, -3), 1),
    ('C4', S.atan(z/(1-x))-y*S.log((1-x)**2+z*z)/2,
     S.Matrix([z, 0, 1-x]), (0, 1, 1, 0, 0), 4),
]
report = []
for name, chi, u, pars, expected_W in cases:
    B = S.Matrix([S.diff(chi, q) for q in xyz])
    Hfull = B.jacobian(xyz)
    U = u.jacobian(xyz)
    residuals = [S.trace(Hfull), S.trace(U), (u.dot(B)-1)]
    residuals += list(Hfull*u-U*B)
    residuals = [S.cancel(S.expand(e)) for e in residuals]
    assert residuals == [0]*len(residuals), (name, residuals)
    B0 = B.subs(zero)
    u0 = u.subs(zero)
    H = Hfull.subs(zero)
    a, h, k, r, t = pars
    assert B0 == S.Matrix([0, 0, 1]) and u0 == S.Matrix([0, a, 1])
    assert H == S.Matrix([[0, h, k], [h, 0, 0], [k, 0, 0]])
    assert U == S.Matrix([[0, r, a*h+k], [t, 0, 0], [-a*h-k, 0, 0]])
    assert U+U.T == S.zeros(3)
    df = 2*H*B0
    third = S.Matrix([S.diff(chi, q, z, z).subs(zero) for q in xyz])
    dg = 4*H*H*B0+2*third
    cross = df.cross(dg)
    W = cross[2]
    assert W == expected_W, (name, W)
    assert cross == W*u0
    # Reflection parity is checked by differentiating the potential; the
    # local odd atan/log branches in the note determine its constant.
    reflected_B = B.subs({y: -y, z: -z}, simultaneous=True)
    reflected_u = u.subs({y: -y, z: -z}, simultaneous=True)
    minus_sigma = S.diag(-1, 1, 1)
    assert all(S.cancel(S.expand(v)) == 0 for v in reflected_B-minus_sigma*B)
    assert reflected_u == minus_sigma*u
    result = dict(case=name, second_jet=list(pars), W=int(W),
                  gradF=list(map(str, df)), gradG=list(map(str, dg)),
                  all_original_equations_zero=True, parity=True,
                  derivative_arithmetic='exact SymPy Cartesian derivatives')
    report.append(result)
    print(name, 'PASSED', 'W=', W, flush=True)

data = dict(cases=report, elapsed_seconds=time.time()-start,
            result='All four exact analytic germs pass independent Cartesian audit')
Path('swarm/X29/runs/degenerate_audit.json').write_text(json.dumps(data, indent=2))
print(json.dumps(data, indent=2), flush=True)
