"""M25: generators of the line system by stage, prolongation, and the stage-by-stage linear structure (mod p).

Generators (all polynomials in the invariant jets, linear in the jets of their top stage):
   T^k_p := (Delta^k Th)_{p,0},   D^k_p := (Delta^k Dn)_{p,0}   (p odd, k >= 0),  stage p + 4 + k,
and their conjugates.  The differential ideal they generate (plain derivation D on the jets) is the line system.
"""
import sys, time, random
from linesys import *
from flint import nmod_mpoly_ctx, nmod_mat


def generators(L, verbose=False, full=False):
    """all generators T^k_p, D^k_p of actual stage p + 4 + k <= L (nominal stage p + 4 + 2k <= 2L - 5).
    Computed in the ring of jets of stage <= L with higher jets killed (see linesys.Ring); full=True uses the
    ring of all jets of stage <= 2L - 5 instead (slow; for checking the killing)."""
    Nser = max(L, 2 * L - 5)
    S = build(Nser) if full else build(L, Nser=Nser)
    R = S['R']; cw = chi_weight(R)
    gens = []
    for nm in ('Th', 'Dn'):
        ser = S[nm]; k = 0
        while ser.N >= 1:
            for p in range(1, ser.N + 1, 2):
                if p + 4 + k > L:
                    continue
                f = ser.get(p, 0)
                top, vs = top_stage(R, f, cw)
                assert top == p + 4 + k, (nm, k, p, top)
                gens.append(dict(kind=nm[0], k=k, p=p, stage=top, f=f, name='%s^%d_%d' % (nm[0], k, p)))
            ser = lap(ser); k += 1
            if verbose:
                print('  lap', nm, k, flush=True)
    return R, S, gens


def prolong(R, gens, L, conj=True):
    """equations by stage: stage -> list of (name, poly); includes conjugates and D-derivatives up to stage L"""
    eqs = {}
    for g in gens:
        fs = [(g['name'], g['f'])]
        if conj:
            fs.append((g['name'] + 'c', R.conj(g['f'])))
        for nm, f in fs:
            s = g['stage']; j = 0
            while s <= L:
                eqs.setdefault(s, []).append((nm + ("'" * j), f))
                if s == L:
                    break
                f = R.D(f); s += 1; j += 1
    return eqs


def stage_vars(R, s):
    cw = chi_weight(R)
    return [i for i, c in enumerate(cw) if c == s]


class Mod:
    """evaluation of fmpq_mpoly over F_p"""
    def __init__(self, R, p):
        self.R, self.p = R, p
        self.ctx = nmod_mpoly_ctx.get(R.names, p, Ordering.degrevlex)
        self.gens = self.ctx.gens()

    def conv(self, f):
        p = self.p
        d = {}
        for mon, co in f.to_dict().items():
            d[mon] = int(co.p) * pow(int(co.q), -1, p) % p
        return self.ctx.from_dict(d)
