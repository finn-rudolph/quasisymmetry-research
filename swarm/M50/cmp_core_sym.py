"""M50: compare the SYMBOLIC e50 + Singular core (elim_line.py ... sym) with CORE10, both over Q[h0, g0, s0].
 (P) proportionality over Q(h0, g0, s0) (exact): same support in the core variables, f_m g_m0 = g_m f_m0;
 (I) at random (h0, g0, s0) mod P in Singular: std of the stage-<=9 parts equal, stage-10 parts span the same space
     modulo the stage-9 ideal (as cmp_core.py).
usage: cmp_core_sym.py <core file> [n_points=3]
"""
import sys, os, gzip, json, hashlib, re, subprocess, time, random
from fractions import Fraction
import flint
from flint import Ordering
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cmp_core import CFILE, CORE, TERM
from cmp_point import rank_of

NAMES = ['h0', 'g0', 's0'] + CORE


def load_core10(ctx):
    raw = gzip.open(CFILE, 'rb').read()
    J = json.loads(raw)
    names = J['names']
    out = {}
    for key in ('stage9', 'stage10'):
        polys = []
        for P in J[key]['polys']:
            dct = {}
            for ex, c in P:
                mon = [0] * len(NAMES)
                for i, e in enumerate(ex):
                    if e:
                        mon[NAMES.index(names[i])] = int(e)
                fr = Fraction(c)
                dct[tuple(mon)] = flint.fmpq(fr.numerator, fr.denominator)
            polys.append(ctx.from_dict(dct))
        out[key] = polys
    return out, hashlib.sha256(raw).hexdigest()


def parse_q(s, ctx):
    s = s.strip().replace(' ', '')
    acc = {}
    for sign, body in TERM.findall(s):
        c = 1
        mon = [0] * len(NAMES)
        for fac in body.split('*'):
            if fac[0].isdigit():
                c *= int(fac)
            else:
                v, e = (fac.split('^') + ['1'])[:2]
                mon[NAMES.index(v)] += int(e)
        c = -c if sign == '-' else c
        acc[tuple(mon)] = acc.get(tuple(mon), 0) + c
    return ctx.from_dict({m: flint.fmpq(c) for m, c in acc.items() if c})


def split_p(f, pctx):
    out = {}
    for mon, c in f.to_dict().items():
        out.setdefault(tuple(mon[3:]), {})[tuple(mon[:3])] = c
    return {k: pctx.from_dict(v) for k, v in out.items()}


def proportional(F, G):
    if set(F) != set(G):
        return False
    m0 = next(iter(F))
    return all(F[m] * G[m0] == G[m] * F[m0] for m in F)


def main():
    corefile = sys.argv[1]
    npts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    ctx = flint.fmpq_mpoly_ctx.get(NAMES, ordering=Ordering.degrevlex)
    pctx = flint.fmpq_mpoly_ctx.get(['h0', 'g0', 's0'], ordering=Ordering.degrevlex)
    t0 = time.time()
    C10, sha = load_core10(ctx)
    print('CORE10 sha256 (decompressed) %s; %d + %d polys' % (sha, len(C10['stage9']), len(C10['stage10'])))
    mine = [(int(l.split(' ', 2)[1]), parse_q(l.split(' ', 2)[2], ctx)) for l in open(corefile) if l.startswith('CORE ')]
    print('e50 symbolic core: %d polys, stages %s, terms %s' % (len(mine), [s for s, f in mine], [len(f) for s, f in mine]))
    SC = [split_p(g, pctx) for g in C10['stage10']]
    match = {}
    for i, (st, f) in enumerate(mine):
        F = split_p(f, pctx)
        match[i] = [j for j, G in enumerate(SC) if proportional(F, G)]
    print('(P) e50 polys proportional over Q(h0,g0,s0) to a CORE10 poly: %d of %d; CORE10 matched %d of %d' % (
        sum(1 for v in match.values() if v), len(mine), len({j for v in match.values() for j in v}), len(SC)))
    print('    ', match)
    P = 2147483629
    rng = random.Random(31)
    allok = True
    M9 = [f for s, f in mine if s <= 9]
    M10 = [f for s, f in mine]
    for k in range(npts):
        pv = [rng.randint(1000, P - 1000) for _ in range(3)]

        def spec(f):
            dct = {}
            for mon, c in f.to_dict().items():
                v = int(c.p) % P * pow(int(c.q) % P, -1, P) % P
                for i in range(3):
                    v = v * pow(pv[i], mon[i], P) % P
                dct[tuple(mon[3:])] = (dct.get(tuple(mon[3:]), 0) + v) % P
            terms = []
            for key, v in dct.items():
                if v:
                    mon = '*'.join('%s^%d' % (CORE[i], e) for i, e in enumerate(key) if e)
                    terms.append('%d*%s' % (v, mon) if mon else '%d' % v)
            return '+'.join(terms) if terms else '0'
        L = ['option(redSB);', 'short = 0;', 'ring R = %d, (%s), dp;' % (P, ','.join(CORE)), 'int tt = timer;',
             'ideal A9 = %s;' % ','.join(spec(f) for f in C10['stage9']),
             'ideal B9 = %s;' % ','.join(spec(f) for f in M9),
             'ideal A10 = %s;' % ','.join(spec(f) for f in C10['stage10']),
             'ideal B10 = %s;' % ','.join(spec(f) for f in M10),
             'ideal SA = std(A9); ideal SB = std(B9);',
             'print("STD9 " + string(vdim(SA)) + " " + string(vdim(SB)) + " same " + string(size(reduce(SA, SB)) == 0 && size(reduce(SB, SA)) == 0) + " t " + string(timer - tt));',
             'ideal NA = reduce(A10, SA); ideal NB = reduce(B10, SA); int i;',
             'for (i = 1; i <= ncols(NA); i++) { print("NA " + string(NA[i])); }',
             'for (i = 1; i <= ncols(NB); i++) { print("NB " + string(NB[i])); }', 'quit;']
        sfile = corefile + '.p%d.sing' % k
        open(sfile, 'w').write('\n'.join(L) + '\n')
        out = subprocess.run(['Singular', '-q', '--no-warn', sfile], capture_output=True, text=True, timeout=1200).stdout
        nctx = flint.nmod_mpoly_ctx.get(CORE, ordering=Ordering.degrevlex, modulus=P)
        NA, NB, flags = [], [], []
        for line in out.splitlines():
            if line[:3] in ('NA ', 'NB '):
                acc = {}
                body = line[3:].strip()
                if body != '0':
                    for sign, b in TERM.findall(body):
                        c = 1; mon = [0] * 5
                        for fac in b.split('*'):
                            if fac[0].isdigit():
                                c *= int(fac)
                            else:
                                v, e = (fac.split('^') + ['1'])[:2]
                                mon[CORE.index(v)] += int(e)
                        c = -c if sign == '-' else c
                        acc[tuple(mon)] = (acc.get(tuple(mon), 0) + c) % P
                (NA if line.startswith('NA') else NB).append(nctx.from_dict({m: c for m, c in acc.items() if c}))
            elif line.strip():
                flags.append(line[:150])
        a = [f for f in NA if not f.is_zero()]; b = [f for f in NB if not f.is_zero()]
        ra, rb, rab = rank_of(a, P), rank_of(b, P), rank_of(a + b, P)
        ok = (ra == rb == rab) and any(' same 1 ' in x for x in flags)
        allok &= ok
        print('(I) (h0,g0,s0) = %s mod P: %s; stage 10 mod stage-9 ideal: ranks %d %d %d -> %s' % (
            pv, ' | '.join(flags), ra, rb, rab, 'EQUAL' if ok else 'DIFFERENT'), flush=True)
    print('RESULT', 'AGREE' if allok else 'DISAGREE', '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
