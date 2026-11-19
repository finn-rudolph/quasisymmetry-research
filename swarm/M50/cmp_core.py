"""M50 step 3, part 3: compare the core of the Singular line elimination (elim_line.py) with CORE10 restricted to the line.

CORE10: rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz, 'stage9' (5 polys) and 'stage10' (19 polys) in
(h0, g0, s0, s1v, s2v, nr2, nr3, ni2); restricted to h0, g0, s0 = base + t * dir.  (Loaded with this file's own
reader; sha256 of the decompressed file printed.)
Tests:
 (P) proportionality over Q(t): each e50 core poly against each CORE10 poly (same support in the core variables and
     f_m g_m0 = g_m f_m0 for all monomials m);
 (I) at random t mod a large prime, in Singular: std(stage-9 part) equal (reduced bases), and the stage-10 parts span the
     same F_p-space modulo the stage-9 ideal (normal forms, ranks), each side reduced by the other's std as well.
usage: cmp_core.py <core file from elim_line.py> [base] [dir]
"""
import sys, os, gzip, json, hashlib, re, subprocess, time, random
from fractions import Fraction
import flint
from flint import Ordering

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CFILE = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
CORE = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
NAMES = ['h0', 'g0', 's0'] + CORE + ['t']
TERM = re.compile(r'([+-]?)([^+-]+)')


def load_core10(ctx, base, d):
    raw = gzip.open(CFILE, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    J = json.loads(raw)
    names = J['names']
    gen = dict(zip(NAMES, ctx.gens()))
    imgs = [gen[n] for n in NAMES]
    t = gen['t']
    for k, n in enumerate(('h0', 'g0', 's0')):
        imgs[k] = ctx.constant(flint.fmpq(base[k].numerator, base[k].denominator)) + \
            ctx.constant(flint.fmpq(d[k].numerator, d[k].denominator)) * t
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
            polys.append(ctx.from_dict(dct).compose(*imgs))
        out[key] = polys
    return out, sha, J['elim']


def parse_q(s, ctx):
    s = s.strip().replace(' ', '')
    if s == '0':
        return ctx.from_dict({})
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
        mon = tuple(mon)
        acc[mon] = acc.get(mon, 0) + c
    return ctx.from_dict({m: flint.fmpq(c) for m, c in acc.items() if c})


def split_t(f):
    """{core monomial: fmpq_poly in t}"""
    it = NAMES.index('t')
    out = {}
    for mon, c in f.to_dict().items():
        key = tuple(e for i, e in enumerate(mon) if i != it)
        out.setdefault(key, {})[mon[it]] = c
    res = {}
    for key, dd in out.items():
        n = max(dd)
        res[key] = flint.fmpq_poly([dd.get(i, 0) for i in range(n + 1)])
    return res


def proportional(F, G):
    if set(F) != set(G):
        return False
    m0 = next(iter(F))
    f0, g0 = F[m0], G[m0]
    return all(F[m] * g0 == G[m] * f0 for m in F)


def main():
    corefile = sys.argv[1]
    base = [Fraction(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '1,-2,3/2').split(',')]
    d = [Fraction(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '2,3,5').split(',')]
    ctx = flint.fmpq_mpoly_ctx.get(NAMES, ordering=Ordering.degrevlex)
    t0 = time.time()
    C10, sha, elim = load_core10(ctx, base, d)
    print('CORE10 file sha256 (decompressed) %s; stage9 %d, stage10 %d polys; restricted in %.1fs' % (
        sha, len(C10['stage9']), len(C10['stage10']), time.time() - t0))
    mine = []
    for line in open(corefile):
        if line.startswith('CORE '):
            _, st, p = line.split(' ', 2)
            mine.append((int(st), parse_q(p, ctx)))
    fault = os.environ.get('M50_FAULT', '')
    if fault in ('c9', 'c10'):                     # negative controls: perturb one e50 core polynomial
        k = [i for i, (st, f) in enumerate(mine) if (st <= 9) == (fault == 'c9')][-1]
        st, f = mine[k]
        mine[k] = (st, f + ctx.gens()[NAMES.index('s1v')] ** 2)
        print('NEGATIVE CONTROL %s: s1v^2 added to e50 core polynomial %d (stage %d)' % (fault, k, st))
    print('e50 line core: %d polys, stages %s' % (len(mine), [s for s, f in mine]))
    M9 = [f for s, f in mine if s <= 9]
    M10 = [f for s, f in mine]
    # (P) proportionality
    SC = [split_t(g) for g in C10['stage10']]
    SM = [split_t(f) for s, f in mine]
    match = []
    for i, F in enumerate(SM):
        js = [j for j, G in enumerate(SC) if proportional(F, G)]
        match.append(js)
    nprop = sum(1 for js in match if js)
    covered = sorted({j for js in match for j in js})
    print('(P) e50 polys proportional to a CORE10 poly: %d of %d; CORE10 polys matched: %d of %d' % (
        nprop, len(SM), len(covered), len(SC)))
    print('    matches (e50 index -> CORE10 indices):', {i: js for i, js in enumerate(match)})
    S9 = [split_t(g) for g in C10['stage9']]
    m9 = [any(proportional(split_t(f), G) for G in S9) for f in M9]
    print('    stage-9 part: e50 %d polys, %d proportional to a CORE10 stage-9 poly' % (len(M9), sum(m9)))
    json.dump({'match': match, 'sha': sha}, open(corefile + '.match.json', 'w'))
    # (I) ideal comparison at random t mod P, Singular
    P = 2147483629
    rng = random.Random(11)
    it = NAMES.index('t')
    allok = True
    for trial in range(3):
        tv = rng.randint(1000, P - 1000)

        def spec(f):
            dct = {}
            for mon, c in f.to_dict().items():
                v = int(c.p) % P * pow(int(c.q) % P, -1, P) * pow(tv, mon[it], P) % P
                key = tuple(e for i, e in enumerate(mon) if i != it)
                dct[key] = (dct.get(key, 0) + v) % P
            terms = []
            for key, v in dct.items():
                if not v:
                    continue
                mon = '*'.join('%s^%d' % (CORE[i], e) for i, e in enumerate(key[3:]) if e)
                terms.append('%d*%s' % (v, mon) if mon else '%d' % v)
            return '+'.join(terms) if terms else '0'
        L = ['option(redSB);', 'short = 0;', 'ring R = %d, (%s), dp;' % (P, ','.join(CORE)), 'int tt = timer;',
             'ideal A9 = %s;' % ','.join(spec(f) for f in C10['stage9']),
             'ideal B9 = %s;' % ','.join(spec(f) for f in M9),
             'ideal A10 = %s;' % ','.join(spec(f) for f in C10['stage10']),
             'ideal B10 = %s;' % ','.join(spec(f) for f in M10),
             'ideal SA = std(A9); ideal SB = std(B9);',
             'print("STD9 " + string(vdim(SA)) + " " + string(vdim(SB)) + " same " + string(size(reduce(SA, SB)) == 0 && size(reduce(SB, SA)) == 0) + " t " + string(timer - tt));',
             'ideal NA = reduce(A10, SA); ideal NB = reduce(B10, SA);',
             'int i; for (i = 1; i <= ncols(NA); i++) { print("NA " + string(NA[i])); }',
             'for (i = 1; i <= ncols(NB); i++) { print("NB " + string(NB[i])); }',
             'ideal S10a = std(A10); ideal S10b = std(B10);',
             'print("STD10 " + string(size(S10a)) + " " + string(size(S10b)) + " unit " + string(S10a[1] == 1) + " " + string(S10b[1] == 1));',
             'quit;']
        sfile = corefile + '.t%d.sing' % trial
        open(sfile, 'w').write('\n'.join(L) + '\n')
        out = subprocess.run(['Singular', '-q', '--no-warn', sfile], capture_output=True, text=True, timeout=1200).stdout
        open(sfile + '.out', 'w').write(out)
        nctx = flint.nmod_mpoly_ctx.get(CORE, ordering=Ordering.degrevlex, modulus=P)
        NA, NB = [], []
        flags = []
        for line in out.splitlines():
            if line.startswith('NA ') or line.startswith('NB '):
                s = line[3:].strip()
                acc = {}
                if s != '0':
                    for sign, body in TERM.findall(s):
                        c = 1; mon = [0] * 5
                        for fac in body.split('*'):
                            if fac[0].isdigit():
                                c *= int(fac)
                            else:
                                v, e = (fac.split('^') + ['1'])[:2]
                                mon[CORE.index(v)] += int(e)
                        c = -c if sign == '-' else c
                        acc[tuple(mon)] = (acc.get(tuple(mon), 0) + c) % P
                f = nctx.from_dict({m: c for m, c in acc.items() if c})
                (NA if line.startswith('NA') else NB).append(f)
            elif line.startswith('STD'):
                flags.append(line)
            elif line.strip():
                flags.append('SINGULAR: ' + line[:150])
        sys.path.insert(0, HERE)
        from cmp_point import rank_of
        a = [f for f in NA if not f.is_zero()]
        b = [f for f in NB if not f.is_zero()]
        ra, rb, rab = rank_of(a, P), rank_of(b, P), rank_of(a + b, P)
        ok = (ra == rb == rab) and any(' same 1 ' in x for x in flags)
        allok &= ok
        print('(I) t = %d mod P: %s; stage-10 modulo stage-9 ideal: ranks CORE10 %d, e50 %d, joint %d -> %s' % (
            tv, ' | '.join(flags), ra, rb, rab, 'EQUAL' if ok else 'DIFFERENT'))
    print('RESULT', 'AGREE' if allok else 'DISAGREE', '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
