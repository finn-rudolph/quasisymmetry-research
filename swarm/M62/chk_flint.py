"""M62 Part A, first checker (python-flint): (A1) and (A2) from the FILES (not from memory), with stages and bijection.
Supersedes the prior check's comparisons (prior/harm_sym.py compares in memory and accepts a partner of another stage;
prior/cmp_cores_prop.py reads CORE10 through M49's cache and does not compare stages).  Own text parser; CORE10 from
the cluster file (json + gzip).  Prints the sha256 of every file it reads.

(A1)  chk_flint.py a1 <e50 dump .sing> <qexp dump .json> [name=value: specialise the qexp rows, drop zero rows]
      E_i, Q_j (stage of Q_j <= stage of E_i, equal jet supports) are proportional over Q(h0, g0, s0):
      E_i c_Q(m0) - Q_j c_E(m0) == 0 for a jet monomial m0 of Q_j (c_.(m0) its coefficient, a polynomial in h0, g0, s0),
      and the ratio c_Q/c_E is a constant times a Laurent monomial in h0, g0, s0.  PASS iff every qexp row has such a
      partner of the SAME stage (one e50 row each), and every other e50 row is such a multiple of a qexp row of lower or
      equal stage (a duplicate: qexp drops a condition identical to an earlier one, e50 does not).
(A2)  chk_flint.py a2 <e50 core file> <e50 core .log> <CORE10 .json.gz>
      E_i == +-C_j (same stage), C_14 == (2h0 - g0) C_2, bijection E <-> C minus {C_14}; pivots equal up to sign.
"""
import sys, os, re, json, gzip, hashlib, time
from flint import fmpq_mpoly_ctx, fmpq, Ordering

PARS = ['h0', 'g0', 's0']
TOK = re.compile(r'\s*([+-]?)\s*([^+-]+)')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()


def parse(s, ix, n):
    """integer-coefficient polynomial text -> {exponent tuple: int}"""
    d = {}
    s = s.strip()
    if s == '0':
        return d
    pos = 0
    for m in TOK.finditer(s):
        assert m.start() == pos, 'parse error at %d' % pos
        pos = m.end()
        sign, body = m.group(1), m.group(2)
        c, e = 1, [0] * n
        for f in body.strip().split('*'):
            if f.isdigit():
                c *= int(f)
            else:
                v, _, k = f.partition('^')
                e[ix[v]] += int(k) if k else 1
        if sign == '-':
            c = -c
        key = tuple(e)
        d[key] = d.get(key, 0) + c
    assert pos == len(s), 'trailing text'
    return {k: v for k, v in d.items() if v}


def mk_ctx(names):
    names = PARS + sorted(set(names) - set(PARS))
    return fmpq_mpoly_ctx.get(names, Ordering.degrevlex), names


def ident_set(texts):
    out = set()
    for t in texts:
        out |= set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', t))
    return out


def jet_coeff(F, m0, npar):
    return {tuple(m[:npar]) + (0,) * (len(m) - npar): c for m, c in zip(F.monoms(), F.coeffs()) if tuple(m[npar:]) == m0}


def is_mono(P):
    return len(P) == 1


def a1(dump, qjson, spec=None):
    print('e50 dump %s sha256 %s' % (dump, sha(dump)))
    print('qexp dump %s sha256 %s' % (qjson, sha(qjson)))
    txt = open(dump).read()
    m = re.search(r'ideal RAW =\n(.*);\nintvec ST = ([0-9,]+);', txt, re.S)
    rows = m.group(1).split(',\n')
    ste = [int(x) for x in m.group(2).split(',')]
    D = json.load(open(qjson))
    qn = D['names']
    ctx, names = mk_ctx(ident_set(rows) | set(qn))
    ix = {v: i for i, v in enumerate(names)}
    E = [ctx.from_dict(parse(r, ix, len(names))) for r in rows]
    pos = [ix[v] for v in qn]
    Q, stq, labs = [], [], []
    for st, lab, dd in D['conds']:
        d = {}
        for k, v in dd.items():
            e = [0] * len(names)
            for p, x in zip(pos, k.split(',')):
                e[p] = int(x)
            num, _, den = v.partition('/')
            d[tuple(e)] = fmpq(int(num), int(den) if den else 1)
        Q.append(ctx.from_dict(d)); stq.append(st); labs.append(lab)
    if spec:                                         # specialise the qexp side after its elimination (e.g. h0=0)
        nm, val = spec.split('=')
        Q = [F.subs({nm: fmpq(int(val))}) for F in Q]
        keep = [j for j, F in enumerate(Q) if not F.is_zero()]
        print('qexp rows specialised at %s: %d become zero: %s' % (spec, len(Q) - len(keep),
                                                                  ['%d:%s' % (stq[j], labs[j]) for j in range(len(Q)) if j not in keep]))
        Q, stq, labs = [Q[j] for j in keep], [stq[j] for j in keep], [labs[j] for j in keep]
    print('e50 rows %d, qexp rows %d' % (len(E), len(Q)), flush=True)
    npar = len(PARS)
    supp = lambda F: frozenset(tuple(m[npar:]) for m in F.monoms())
    SE, SQ = [supp(F) for F in E], [supp(F) for F in Q]
    rel = {}                                         # (i, j) -> ratio text, for stq[j] <= ste[i], monomial ratio only
    nonmono = []
    for i, Fe in enumerate(E):
        for j, Fq in enumerate(Q):
            if stq[j] > ste[i] or Fe.is_zero() or Fq.is_zero() or SE[i] != SQ[j]:
                continue
            m0 = tuple(Fq.monoms()[0][npar:])
            cq, ce = ctx.from_dict(jet_coeff(Fq, m0, npar)), ctx.from_dict(jet_coeff(Fe, m0, npar))
            if ce.is_zero() or not (Fe * cq - Fq * ce).is_zero():
                continue
            g = cq.gcd(ce)
            num, den = cq / g, ce / g
            if is_mono(num) and is_mono(den):        # ratio = const * h0^a g0^b s0^c (a, b, c in Z)
                const = num.coeffs()[0] / den.coeffs()[0]
                ex = [a - b for a, b in zip(num.monoms()[0][:npar], den.monoms()[0][:npar])]
                rel[(i, j)] = str(const) + ''.join('*%s^%d' % (PARS[k], ex[k]) for k in range(npar) if ex[k])
            else:
                nonmono.append((i, j, '(%s)/(%s)' % (num, den)))
    # each qexp row gets one e50 partner of the SAME stage (first free one); the remaining e50 rows must be duplicates:
    # proportional to a qexp row of stage <= their own (qexp drops a condition identical to an earlier one; e50 does not)
    prim, used = {}, set()
    for j in range(len(Q)):
        for i in range(len(E)):
            if i not in used and ste[i] == stq[j] and (i, j) in rel:
                prim[j] = i; used.add(i)
                break
    dup = {i: [j for j in range(len(Q)) if (i, j) in rel] for i in range(len(E)) if i not in used}
    badq = ['%d:%s' % (stq[j], labs[j]) for j in range(len(Q)) if j not in prim]
    bad = [i for i, js in dup.items() if not js]
    ratios = {}
    for j, i in prim.items():
        ratios.setdefault(rel[(i, j)], []).append('%d:%s' % (stq[j], labs[j]))
    for r, v in sorted(ratios.items(), key=lambda kv: -len(kv[1])):
        print('  ratio qexp/e50 = %s: %d rows%s' % (r, len(v), '' if len(v) > 5 else ' ' + str(v)))
    for i, js in sorted(dup.items()):
        if js:
            print('  e50 row %d (stage %d) has no same-stage partner left: duplicate of qexp %s' % (
                i, ste[i], ['%d:%s ratio %s' % (stq[j], labs[j], rel[(i, j)]) for j in js]))
    if nonmono:
        print('  proportional with a NON-monomial ratio: %s' % nonmono[:5])
    print('e50 rows: %d, paired %d, duplicates %d, without partner %s; qexp rows: %d, without a same-stage partner %s' % (
        len(E), len(prim), len(dup) - len(bad), bad, len(Q), badq))
    ok = not bad and not badq and len(prim) == len(Q)
    print('A1 FLINT: %s' % ('PASS (every qexp row = monomial * an e50 row of the same stage; the other e50 rows are '
                            'duplicates of qexp rows of lower or equal stage)' if ok else 'FAIL'))


def a2(core, corelog, c10gz):
    for p in (core, corelog, c10gz):
        print('read %s sha256 %s' % (p, sha(p)))
    lines = [l.rstrip('\n').split(' ', 2) for l in open(core) if l.strip()]
    assert all(t == 'CORE' for t, s, p in lines)
    D = json.load(gzip.open(c10gz, 'rt'))
    cn = D['names']
    piv = {}
    for l in open(corelog):
        mm = re.match(r'^PIVOT (\d+) (\S+) pass \d+ stage (\d+) ', l)
        if mm:
            piv.setdefault(int(mm.group(1)), {}).update(var=mm.group(2), stage=int(mm.group(3)))
        mm = re.match(r'^PIVPOLY (\d+) (\S+)$', l.rstrip('\n'))
        if mm:
            piv.setdefault(int(mm.group(1)), {}).update(poly=mm.group(2))
    ctx, names = mk_ctx(ident_set([p for t, s, p in lines]) | set(D['stage10']['vars']) | set(PARS))
    ix = {v: i for i, v in enumerate(names)}
    pos = {k: ix[v] for k, v in enumerate(cn) if v in ix}

    def from_json(p):
        d = {}
        for mon, c in p:
            e = [0] * len(names)
            for k, x in enumerate(mon):
                if x:
                    e[pos[k]] = int(x)        # KeyError if a variable outside the ring occurs
            num, _, den = c.partition('/')
            d[tuple(e)] = fmpq(int(num), int(den) if den else 1)
        return ctx.from_dict(d)
    C = [from_json(p) for p in D['stage10']['polys']]
    C9 = [from_json(p) for p in D['stage9']['polys']]
    stc = [9 if any((c - c9).is_zero() for c9 in C9) else 10 for c in C]
    E = [ctx.from_dict(parse(p, ix, len(names))) for t, s, p in lines]
    ste = [int(s) for t, s, p in lines]
    print('e50 core %d (stages %s); CORE10 %d (stage 9: %d, each in the stage-10 list: %s)' % (
        len(E), ste, len(C), len(C9), sum(1 for s in stc if s == 9) == len(C9)), flush=True)
    me, mc = {}, {}
    for i, e in enumerate(E):
        for j, c in enumerate(C):
            if ste[i] != stc[j]:
                continue
            for s in (1, -1):
                if (e - c * s).is_zero():
                    me.setdefault(i, []).append((j, s)); mc.setdefault(j, []).append(i)
    h0, g0 = ctx.gens()[ix['h0']], ctx.gens()[ix['g0']]
    f14 = (C[14] - (h0 * 2 - g0) * C[2]).is_zero() and not C[14].is_zero()
    unm = [j for j in range(len(C)) if len(mc.get(j, [])) != 1]
    bad = [i for i in range(len(E)) if len(me.get(i, [])) != 1]
    print('matches e50 i -> CORE10 j (sign): %s' % ' '.join('%d->%d(%+d)' % (i, j, s) for i in sorted(me) for j, s in me[i]))
    print('e50 without a unique partner %s; CORE10 without a unique partner %s; C_14 == (2h0 - g0) C_2: %s' % (bad, unm, f14))
    pv = []
    for k in sorted(piv):
        v, st, ptxt = D['elim'][k - 1]
        a, b = ctx.from_dict(parse(piv[k]['poly'], ix, len(names))), ctx.from_dict(parse(ptxt, ix, len(names)))
        sgn = 1 if (a - b).is_zero() else (-1 if (a + b).is_zero() else 0)
        pv.append(sgn != 0 and piv[k]['var'] == v and piv[k]['stage'] == int(st))
    print('pivots %d vs %d: same variable, stage and polynomial up to sign: %s' % (len(piv), len(D['elim']), all(pv) and len(pv) == len(D['elim'])))
    ok = not bad and unm == [14] and f14 and all(pv) and len(pv) == len(D['elim'])
    print('A2 FLINT: %s' % ('PASS (E = +-C bijectively off C_14, equal stages; C_14 = (2h0 - g0) C_2; pivots equal up to sign)'
                            if ok else 'FAIL'))


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'a1':
        a1(*sys.argv[2:4], spec=(sys.argv[4] if len(sys.argv) > 4 else None))
    else:
        a2(*sys.argv[2:5])
    print('done %.1fs' % (time.time() - t0))
