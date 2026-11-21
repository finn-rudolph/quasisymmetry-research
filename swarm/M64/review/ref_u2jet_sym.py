"""Referee of M64: the 2-jet dictionary at s0 = 0 with (h0, g0) symbolic, from qexp's fields (qexp's own c-jet
solution at stages 5-6; the slaved field u = N / W to degree 2).  Companion of ref_u2jet.py (e50, rational points).
Claim (M40 frame; M31's (x, y, z) = M40's (x, z, -y)): [x^2] u_y = -ni2, [x y] u_x = 2 s1 + 2 ni2 - 2 s0, [x^2] u_z = nr2."""
import sys
sys.path.insert(0, 'swarm/M31')
import qexp
S0 = sys.argv[1] if len(sys.argv) > 1 else '0'
E = qexp.QEng(6, 'sym', 'sym', S0, verbose=False)
for w in (5, 6):
    E.solve_stage(w)
chi, ls = E.chi_at_stage(6)
res = E.fields(chi)
N, W = res['N'], res['W']
Wser, _ = W
W0 = E.canon(Wser[(0, 0, 0)])
print('W(0) =', W0)
zg = E.gen['zg']
inv0 = E.canon(zg * E.c(qexp.Fraction(1, 2)))           # 1 / W0 with W0 = 2 g0
assert E.canon(W0 * inv0 - E.one).is_zero()


def coef(ser, k):
    return ser[0].get(k, E.zero)


# u = N / W to degree 2: u_k = N_k/W0 - N_(k-1) W_1/W0^2 - N_0 W_2/W0^2 + N_0 W_1^2/W0^3 (by degree)
def u2(Ni, mono):
    import itertools
    # collect degree <= 2 terms of N and W
    Nd = {k: E.canon(v) for k, v in Ni[0].items() if sum(k) <= 2}
    Wd = {k: E.canon(v) for k, v in Wser.items() if sum(k) <= 2}
    def mul(A, Bv):
        out = {}
        for ka, va in A.items():
            for kb, vb in Bv.items():
                kk = tuple(a + b for a, b in zip(ka, kb))
                if sum(kk) <= 2:
                    out[kk] = E.canon(out.get(kk, E.zero) + va * vb)
        return out
    # 1/W = inv0 * (1 - w + w^2), w = (W - W0) * inv0
    wv = {k: E.canon(v * inv0) for k, v in Wd.items() if sum(k) >= 1}
    one = {(0, 0, 0): E.one}
    w2 = mul(wv, wv)
    invW = {}
    for dct, sg in ((one, 1), (wv, -1), (w2, 1)):
        for k, v in dct.items():
            invW[k] = E.canon(invW.get(k, E.zero) + v * sg)
    invW = {k: E.canon(v * inv0) for k, v in invW.items()}
    return E.canon(mul(Nd, invW).get(mono, E.zero))


uz31 = u2(N[2], (2, 0, 0))
uy31 = u2(N[1], (2, 0, 0))
ux31_xz = u2(N[0], (1, 0, 1))
g = E.gen
s0 = E.s0
print('[x^2] u_y(40) = -[x^2] u_z(31) =', -uz31)
print('[x y] u_x(40) = -[x z] u_x(31) =', -ux31_xz)
print('[x^2] u_z(40) =  [x^2] u_y(31) =', uy31)
ok = ((-uz31 + g['ni2']).is_zero() and E.canon(-ux31_xz - 2 * g['s1v'] - 2 * g['ni2'] + 2 * s0).is_zero()
      and (uy31 - g['nr2']).is_zero())
print('2-jet dictionary [x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2 - 2 s0, [x^2]u_z = nr2 (h0, g0 symbolic, s0 = %s): %s' % (S0, ok))
