"""Independent rational polynomial audit of X15's saved finite-tail DATA.

No equation/jet assembly code from another lane is imported. Ordinary
monomial coefficients use (x,y,z,t), with t the branch amplitude.
"""
import json
from fractions import Fraction
from pathlib import Path


def clean(p):
    return {a: c for a, c in p.items() if c}


def add(*ps):
    out = {}
    for p in ps:
        for a, c in p.items():
            out[a] = out.get(a, 0) + c
    return clean(out)


def scale(p, c):
    return clean({a: c * b for a, b in p.items()})


def derivative(p, i):
    out = {}
    for a, c in p.items():
        if a[i]:
            b = list(a)
            b[i] -= 1
            out[tuple(b)] = c * a[i]
    return out


def multiply(p, q, cap):
    out = {}
    for a, c in p.items():
        for b, d in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            if sum(k[:3]) <= cap:
                out[k] = out.get(k, 0) + c * d
    return clean(out)


def truncate(p, cap):
    return {a: c for a, c in p.items() if sum(a[:3]) <= cap}


def homogeneous(p, degree):
    return {a: c for a, c in p.items() if sum(a[:3]) == degree}


def dot(v, w, cap):
    return add(*(multiply(a, b, cap) for a, b in zip(v, w)))


def gradient(p):
    return [derivative(p, i) for i in range(3)]


def divergence(v):
    return add(*(derivative(v[i], i) for i in range(3)))


def laplacian(p):
    return divergence(gradient(p))


def directional(v, p, cap):
    return dot(v, gradient(p), cap)


def bracket(v, w, cap):
    return [add(directional(v, w[i], cap),
                scale(directional(w, v[i], cap), -1)) for i in range(3)]


def from_data(rows, amplitude):
    return {tuple(row['monomial']) + (amplitude,): Fraction(row['coefficient'])
            for row in rows}


def const(p):
    return p.get((0, 0, 0, 0), Fraction(0))


data = json.loads(Path('swarm/X15/runs/tail_example.json').read_text())
chi = add(from_data(data['chi0'], 0), from_data(data['chi1'], 1))
u = [add(from_data(data['u0'][i], 0), from_data(data['u1'][i], 1))
     for i in range(3)]
B = gradient(chi)
harmonic = laplacian(chi)
divu = truncate(divergence(u), 8)
br = bracket(u, B, 8)
dotres = add(dot(u, B, 9), {(0, 0, 0, 0): Fraction(-1)})
assert not harmonic and not divu and not dotres and all(not p for p in br)

# To recover homogeneous degree 7 after the two Laplacian derivatives,
# only u.grad F through degree 9 is required. Since u starts at degree 0,
# F through degree 10 is sufficient. Amplitude powers are never truncated.
F = dot(B, B, 10)
Phi7 = homogeneous(laplacian(directional(u, F, 9)), 7)
assert Phi7.get((0, 6, 1, 1)) == -20160
assert all(a[3] == 1 for a in Phi7), 'Unexpected nonlinear amplitude term'

# Independent curl-free identity: u(F) = B.grad(u.B-1)+B.[u,B].
# Retain the additional degrees needed before differentiation.
edot = add(dot(u, B, 10), {(0, 0, 0, 0): Fraction(-1)})
ebr = bracket(u, B, 9)
Phi7_identity = homogeneous(laplacian(add(directional(B, edot, 9),
                                       dot(B, ebr, 9))), 7)
assert Phi7 == Phi7_identity

K = [{(0, 0, 0, 0): Fraction(1)}, {}, {(0, 0, 0, 0): Fraction(1)}]
chi1 = from_data(data['chi1'], 0)
symmetry_coefficient = directional(K, chi1, 9).get((0, 8, 1, 0))
assert symmetry_coefficient == -9

G = directional(B, F, 5)
dF, dG = gradient(F), gradient(G)
cross = [add(multiply(dF[(i+1) % 3], dG[(i+2) % 3], 0),
             scale(multiply(dF[(i+2) % 3], dG[(i+1) % 3], 0), -1))
         for i in range(3)]
G0, W0 = const(G), const(dot(cross, B, 0))
assert G0 == -2 and W0 == -24

H = [[const(derivative(B[i], j)) for j in range(3)] for i in range(3)]
traceH2 = sum(H[i][j] * H[j][i] for i in range(3) for j in range(3))
assert sum(H[i][i] for i in range(3)) == 0 and traceH2 == 12
assert all(H[i][0] + H[i][2] == 0 for i in range(3))
assert H[0][0]*H[1][1] - H[0][1]*H[1][0] == -3
# Hence rank H=2, ker H=span(1,0,1), and characteristic polynomial l^3-6l.

result = {
    'evidence': 'Exact Q arithmetic; independent sparse Cartesian polynomial assembly',
    'input': 'swarm/X15/runs/tail_example.json (chi0,u0,chi1,u1 only)',
    'stage10_all_amplitude_coefficients_zero': True,
    'harmonicity_exact_all_degrees': True,
    'G0': str(G0), 'W0': str(W0),
    'Phi7_y6z_coefficient': '-20160*t',
    'Phi7_identity_independently_matches': True,
    'Phi7_terms': [{'monomial_xyzt': list(a), 'coefficient': str(c)}
                  for a, c in sorted(Phi7.items())],
    'Kgrad_chi1_y8z_coefficient': str(symmetry_coefficient),
    'H_characteristic_polynomial': 'lambda^3-6*lambda',
    'H_kernel': [1, 0, 1],
}
Path('swarm/X21/runs/tail_data_audit.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'Phi7_terms'}, indent=2))
