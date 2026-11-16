"""Check of the coordinate-free form of the principal ODE (theorem.md, Sec. 4, remark 0), exact over Q:
   e_perp . (F' Hess_perp W - W' Hess_perp F) u0  on l  is a unit multiple of R1,
   and the e_par-component vanishes modulo T_{1,0} (i.e. after eliminating gamma_5)."""
from tower import *
from realvars import *
R, S, gens = generators(5)
Gd = {g['name']: g['f'] for g in gens}
F, Om, V = S['F'], S['Om'], S['V']
# frame c_1 = 1: u0 = ups/1 with ups = -V00/Om00; W = -i Om.  Work with Om (= iW) and multiply through by Om00.
# Hess_perp(Phi) applied to the vector ups (complex notation): 2 (Phi_11 ups + 2 Phi_02 conj(ups))
# x-derivatives on l: F' = dx(F)_00, Om' = dx(Om)_00
Fx = S['F'].dx().get(0, 0); Omx = S['Om'].dx().get(0, 0)
V00 = V.get(0, 0); Vb00 = S['Vb'].get(0, 0); Om00 = Om.get(0, 0)
# ups = -V00/Om00, conj(ups) = -Vb00/conj(Om00) = Vb00/Om00  (Om is anti-self-conjugate: conj(Om00) = -Om00)
def hess_on_u(Ser):      # returns Om00 * (Hess_perp Phi) ups  as a complex number (polynomial)
    return (Ser.get(1, 1) * (-V00) + Ser.get(0, 2) * 2 * Vb00) * 2
X = hess_on_u(Om) * Fx - hess_on_u(F) * Omx        # = Om00 * i * (F' Hess W - W' Hess F) u0   (W = -i Om)
print('X terms', len(X), 'depends on gamma_5:', X.degrees()[R.idx['G5_0']], X.degrees()[R.idx['K5_0']])
# eliminate gamma_5 with T^0_1 and its conjugate
T = Gd['T^0_1']; Tb = R.conj(T)
g5, k5 = R.idx['G5_0'], R.idx['K5_0']
aT = T.derivative(g5); aTb = Tb.derivative(k5)
cg, ck = X.derivative(g5), X.derivative(k5)
Xe = X * aT * aTb - cg * aTb * T - ck * aT * Tb
assert Xe.derivative(g5).is_zero() and Xe.derivative(k5).is_zero()
RR = RealRing(R, 3)
img = RR.images()
re, im = RR.reim(RR.convert(Xe, img))
E1 = Gd['D^0_1'] + (R.L0 + R.M0) * Gd['T^0_1']
r1re, r1im = RR.reim(RR.convert(E1, img))
R1 = [q for q, e in r1im.factor()[1] if len(q) > 5][0]
for nm, f in (('real part', re), ('imaginary part', im)):
    if f.is_zero():
        print(nm, ': 0'); continue
    fac = f.factor()
    desc = []
    for q, e in fac[1]:
        if q == R1 or q == -R1: desc.append('R1^%d' % e)
        else: desc.append('(%s)^%d' % (str(q) if len(str(q)) < 60 else '%d terms' % len(q), e))
    print(nm, ':', fac[0], '*', ' * '.join(desc))
