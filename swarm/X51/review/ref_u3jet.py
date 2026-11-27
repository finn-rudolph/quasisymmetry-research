# Last updated 2026-11-27 16:08 by the referee of X51 (Claude Opus 5.5)
"""qexp's slaved field u* = N/W on the symmetry line to degree 3, with (h0, g0, s0) symbolic and qexp's own c-jet
solution at stages 5..L. Checks [x^3]u_y = -ni3 and [x^3]u_z = nr3 in M40's frame (M31's (x, y, z) = M40's (x, z, -y)),
and re-checks the 2-jet ([x^2]u_y = -ni2, [x^2]u_z = nr2, [xy]u_x = 2 s1 + 2 ni2 - 2 s0)."""
import sys
sys.path.insert(0, 'swarm/M31')
import qexp
L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=True)
for w in range(5, L + 1):
    E.solve_stage(w)
chi, ls = E.chi_at_stage(L)
res = E.fields(chi)
N, W = res['N'], res['W']
Wser, _ = W
W0 = E.canon(Wser[(0, 0, 0)])
print('W(0) =', W0)
zg = E.gen['zg']
inv0 = E.canon(zg * E.c(qexp.Fraction(1, 2)))
assert E.canon(W0 * inv0 - E.one).is_zero()
D = 3


def mul(A, Bv):
    out = {}
    for ka, va in A.items():
        for kb, vb in Bv.items():
            kk = tuple(a + b for a, b in zip(ka, kb))
            if sum(kk) <= D:
                out[kk] = E.canon(out.get(kk, E.zero) + va * vb)
    return out


Wd = {k: E.canon(v) for k, v in Wser.items() if sum(k) <= D}
wv = {k: E.canon(v * inv0) for k, v in Wd.items() if sum(k) >= 1}
invW = {(0, 0, 0): E.one}
term = {(0, 0, 0): E.one}
for n in range(1, D + 1):
    term = mul(term, wv)
    for k, v in term.items():
        invW[k] = E.canon(invW.get(k, E.zero) + v * (-1) ** n)
invW = {k: E.canon(v * inv0) for k, v in invW.items()}


def ucomp(i, mono):
    Nd = {k: E.canon(v) for k, v in N[i][0].items() if sum(k) <= D}
    return E.canon(mul(Nd, invW).get(mono, E.zero))


g = E.gen
checks = [
    ('[x^2]u_y(40) = -ni2', -ucomp(2, (2, 0, 0)), -g['ni2']),
    ('[x^2]u_z(40) = nr2', ucomp(1, (2, 0, 0)), g['nr2']),
    ('[xy]u_x(40) = 2 s1 + 2 ni2 - 2 s0', -ucomp(0, (1, 0, 1)), 2 * g['s1v'] + 2 * g['ni2'] - 2 * E.s0),
    ('[x^3]u_y(40) = -ni3', -ucomp(2, (3, 0, 0)), -g['ni3']),
    ('[x^3]u_z(40) = nr3', ucomp(1, (3, 0, 0)), g['nr3']),
]
allok = True
for lab, got, want in checks:
    d = E.canon(got - want)
    ok = d.is_zero()
    allok &= ok
    print(lab, ':', ok, '' if ok else ('difference has %d terms: %s' % (len(d), str(d)[:400])))
print('ALL', allok)
sys.exit(0 if allok else 3)
