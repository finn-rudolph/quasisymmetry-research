"""Single S6 quartic control for the M179 brief. Run from the project root."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from flint import fmpq as Q, fmpq_mpoly_ctx, fmpq_mpoly

sys.path.insert(0, 'swarm/M23')
from engine_p import EngineP
from engine_g0 import EngineG0

# Specialize S6's proposed profiles at nu = 1, I2 = 2.
profile = dict(I2=2, nu=1, ni=1, pp2=0, e40=0, e31=0, e22=0, e13=0, e04=0)
ctx = fmpq_mpoly_ctx.get(['n','H','I2'])
for line in Path('rounds/R22/strategy/quartic.txt').read_text().splitlines():
    if ' = ' in line:
        key, expr = line.split(' = ')
        profile[key] = fmpq_mpoly(expr, ctx)(1, 1, 2)
assert profile['pp'] == 4

# Keep M23's pressure recurrence and the cubic beta source only. On this conic
# k'=P(k-4/k), P'=1-k^2/4, T=1/4, sigma=-4P/k^2.
class Conic(EngineP):
    setB, Tinv3 = EngineG0.setB, EngineG0.Tinv3

    def __init__(self):
        self.names = ["P0","k0","L","u","v"]
        self.idx = {s:i for i,s in enumerate(self.names)}
        self.ctx = fmpq_mpoly_ctx.get(self.names)
        self.zero, self.one = self.ctx.constant(0), self.ctx.constant(1)
        self.g = g = dict(zip(self.names, self.ctx.gens()))
        g.update({s:self.ctx.constant(q) for s,q in profile.items()})
        self.nu = self.nui = g["nui"] = self.one
        self.eta = Q(1)
        self.u, self.v = g["u"], g["v"]
        self.q = self.u**2+self.v**2
        self.V, self.f, self.cond = {}, {}, {}
        p, k, t = g["P0"], g["k0"], g["L"]
        self.kap, self.d, self.a = k, k, t
        self.relL = k*t-1
        self.conic = p*p + k*k/4 + self.one/16
        self.sig = -4*p*t*t
        self.b = -4*p*t
        self.tau = self.one*Q(9,4)-t*t
        self.dtab = {'L':-p*(t-4*t**3), 'k0':p*(k-4*t), 'P0':1-k*k/4}
        self.iota = {0:self.nu, 2:g['j2'], 4:self.zero}

    def red(self, poly):
        return divmod(divmod(poly, self.conic)[1], self.relL)[1]

    def dphi(self, poly):
        return self.red(sum((poly.derivative(self.idx[s])*v for s,v in self.dtab.items()), self.zero))

e = Conic()
assert e.dphi(e.conic) == e.dphi(e.relL) == 0
e.setB()
e.first_order()
assert not e.level(2)[1]
c, q = e.level(3)
assert not c[2] and not q
c43 = e.level(4)[0][3]
p, k = e.g['P0'], e.g['k0']
assert c43 == p*(-Q(2,5)*k**4 - Q(1,10)*k**2 + Q(8209,80))
print('M23 at nu=1, I2=2, pp=4. Lower rows vanish. C43 =', c43)
print('Since P/k tends to J/2, [t^7](t^12 C43) = -J/5.')

# X87 comparison. If scratch is absent, regenerate in our own directory.
source = Path('swarm/X87/scratch/fast_7_4.json')
if not source.is_file():
    sys.path.insert(0, 'swarm/X87')
    import fast_pole
    fast_pole.SCRATCH = Path('swarm/M179/scratch')
    fast_pole.FastPole(7).compute(4, 'pilot')
    source = fast_pole.SCRATCH / 'pilot.json'
raw = source.read_bytes()
assert sha256(raw).hexdigest() == 'c90354847b3f2e26fcda23d8f5ef6425c8c807e17c19a374f2b94f5c0e473a1f'
data = json.loads(raw)
ctx = fmpq_mpoly_ctx.get(data['names'])
g = dict(zip(data['names'], ctx.gens()))
J = g['J']
# P/k = (J/2) sqrt(1+t^2/4), L=(P/k)(1-4t^2), z=1/4-t^2.
values = {s:ctx.constant(q) for s,q in profile.items()}
values.update(X0=ctx.constant(0), L1=ctx.constant(0), L2=-31*J/16,
              Z0=ctx.constant(Q(1,4)), Z2=ctx.constant(-1), Z3=ctx.constant(0))
def evaluate(expr):
    f = fmpq_mpoly(expr, ctx)
    return divmod(f.compose(*(values.get(s,g[s]) for s in data['names'])), J*J+1)[1]
for name,row in data['rows'].items():
    for order,expr in row.items():
        assert evaluate(expr) == (-J/5 if (name,order)==('C43','7') else 0), (name,order)
assert data['weights']['C43'] == 12 and evaluate(data['rows']['C43']['7']) == -J/5
print('X87 at this point agrees for both signs. Only C43 at order 7 survives.')
