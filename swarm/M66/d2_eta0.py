# Last updated 2026-11-22 01:43 by M66 (Claude Fable 5.2)
"""M66 d2: the stratum eta = 0 (P = h = 0), S != 0, W0 != 0: which 3-jet data replace the pivots eta and sigma eta.

Pooled engine at stage 10 with the background of engine G1 at chosen level-3 coordinates: random 3-jet; then the
level-3 kk coordinates c_k = t6 - i t7 set to 0 (c_k is the free part of the axis derivative of Hess_perp chi and of
the strain: [xz]u_x = ... + 2 t6, [yz]u_x = ... + 2 t7); then only one of them 0.  Prints fibre, rank, filtration.
usage: swarm/sw run M66 swarm/M66/d2_eta0.py
"""
import sys
import random
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/M66/prior')
import general_pooled as gp
from m66lib import *

L = 10
rng = random.Random(7)


def rr():
    v = Fr(rng.randint(-9, 9), rng.randint(1, 7))
    return v if v else Fr(1, 3)


def topoly(f):
    return {e[:3]: Fr(str(c)) for e, c in f.to_dict().items()}


def filt(j2v, t3v, w4v, label):
    E = Engine(5, verbose=False, j2=[cst(v) for v in j2v], sub3=[cst(v) for v in t3v], sub4=[cst(v) for v in w4v])
    chi_t, u_t = topoly(E.bg[0]), [topoly(c) for c in E.bg[1]]
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        chi, u = gp.background(tuple(j2v), rng, 0, target=(chi_t, u_t))
    lv = [L - 3, L - 2, L - 1]
    unk = [e for k in lv for e in gp.unknowns(k)]
    B = gp.pgrad(chi)
    F = gp.pdot(B, B)
    gF = gp.pgrad(F)
    bcols, pcols = [], []
    for e in unk:
        f, w = gp.unit(e)
        bcols.append(gp.rows(gp.linres(chi, u, f, w), lv))
        b = gp.pgrad(f)
        raw = gp.padd(gp.pdot(w, gF), gp.pdot(u, gp.pgrad(gp.psc(2, gp.pdot(B, b)))))
        pcols.append(gp.degpart(gp.plap(gp.degpart(raw, L - 2)), L - 4))
    bkeys = sorted(set().union(*[set(c) for c in bcols]))
    allrows = gp.monos(L - 4)
    lin = gp.Lin('exact')
    K = lin.kernel(lin.mat(bcols, bkeys))
    img = lin.mat(pcols, allrows) * K
    fl = []
    for k in range(1, 5):
        idx = [i for i, m in enumerate(allrows) if m[2] >= k]
        fl.append(lin.sub_rows(img, idx).rank())
    print('%-46s fibre %2d, filtration (z^>=1,2,3,4) %s, coker %d' % (label, K.ncols() - 14, fl, 21 - fl[0]), flush=True)


t3 = [rr() for _ in range(8)]
w4 = [rr() for _ in range(9)]
gen = [rr() for _ in range(5)]
eta0 = [Fr(0), Fr(0)] + gen[2:]
z = Fr(0)
filt(gen, t3, w4, 'generic 2-jet, random 3-jet')
filt(eta0, t3, w4, 'eta = 0, random 3-jet')
filt(eta0, t3[:6] + [z, z], w4, 'eta = 0, c_k = 0 (t6 = t7 = 0)')
filt(eta0, t3[:6] + [t3[6], z], w4, 'eta = 0, t7 = 0')
filt(eta0, t3[:6] + [z, t3[7]], w4, 'eta = 0, t6 = 0')
filt(gen, t3[:6] + [z, z], w4, 'generic 2-jet, c_k = 0 (control)')
