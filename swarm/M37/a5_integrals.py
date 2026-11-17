"""M37 a5: first integrals of the motion along the axis beyond W and det Q (Lemma C), on M36's real stage-9 jet.
Where W != 0, H = B.grad G and W are functions of (F, G); with
    W_F = det(grad W, grad G, B)/W,  W_G = det(grad F, grad W, B)/W,  H_F = det(grad H, grad G, B)/W,  H_G = det(grad F, grad H, B)/W
(as functions on a neighbourhood) one has on solutions:
  (i)   u.grad W = 0, u.grad H = 0 (so the decompositions are exact);
  (ii)  harmonicity:  -G W_F + W H_G - H W_G = 0 identically;  on the axis: H_G = 0, H_F = -det Hess_perp psi;
  (iii) every (F,G)-derivative of H, W restricted to the axis is constant along it:  D^k (W_F, W_G, H_F, H_FF, ...) = 0.
The script prints the residuals at the base point (series arithmetic, float64).
usage: a5_integrals.py [json jet] [d]"""
import sys, json
sys.path.insert(0, 'swarm/M36')
import numpy as np
from jetsys import JetSys
from axis import series_from_jet, AxisData

fn = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M36/runs/real_jet9_a.json'
d = int(sys.argv[2]) if len(sys.argv) > 2 else 7
J = json.load(open(fn))
S = JetSys(J['L'])
X = S.zero()
for k, val in J['chi'].items():
    X[S.ic[tuple(int(a) for a in k.split(','))]] = float(val)
for c in range(3):
    for k, val in J['u'][c].items():
        X[S.iu[c][tuple(int(a) for a in k.split(','))]] = float(val)
R, chi, u = series_from_jet(S, X, d)
A = AxisData(R, chi, u)
V = A.V
gF = V.grad(A.F); gG = V.grad(A.G); gW = V.grad(A.W); gH = V.grad(A.Hf)
iW = R.inv(A.W)
dF = lambda g: R.mul(V.det(g, gG, A.B), iW)       # d/dF at fixed G of a u-invariant function with gradient g
dG = lambda g: R.mul(V.det(gF, g, A.B), iW)
W_F, W_G, H_F, H_G = dF(gW), dG(gW), dF(gH), dG(gH)
v = lambda f: f[0]
print('u.grad of F, G, H, W at 0 and first D-derivative:')
for nm, f in (('F', A.F), ('G', A.G), ('H', A.Hf), ('W', A.W)):
    uf = V.dirder(u, f)
    print('  u(%s) = %+.2e, D u(%s) = %+.2e' % (nm, v(uf), nm, v(A.D(uf))))
print('on the axis: H = %+.2e, H_G = %+.2e, H_F + det Q = %+.2e  (det Q = %+.6f)' % (v(A.Hf), v(H_G), v(H_F) + v(A.detQ), v(A.detQ)))
harm = -R.mul(A.G, W_F) + R.mul(A.W, H_G) - R.mul(A.Hf, W_G)
print('harmonicity identity -G W_F + W H_G - H W_G: value %+.2e, max |coefficient| through degree 2: %.2e' % (v(harm), np.abs(harm[R.deg <= 2]).max()))
names = [('W_F', W_F), ('W_G', W_G), ('H_F', H_F), ('H_G', H_G)]
H_FF = dF(V.grad(H_F)); H_FG = dG(V.grad(H_F)); H_GG = dG(V.grad(H_G)); H_GF = dF(V.grad(H_G))
names += [('H_FF', H_FF), ('H_FG', H_FG), ('H_GF', H_GF), ('H_GG', H_GG)]
print('first integrals (value at the point; D, D^2 along the axis):')
for nm, f in names:
    print('  %-5s %+.8f   D %+.2e   D^2 %+.2e' % (nm, v(f), v(A.D(f)), v(A.Dk(f, 2))))
# harmonicity at first order gives two relations among the level-3 constants: d/dF and d/dG of the identity at the axis
print('relations from harmonicity at first order:  W H_FG - W_F (..):')
print('   d/dG: -W_F + W H_GG - H_G W_G ... = %+.2e' % v(dG(V.grad(harm))))
print('   d/dF:  W H_GF + W_F H_G - H_F W_G = %+.2e' % v(dF(V.grad(harm))))
