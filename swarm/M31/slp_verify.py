"""Independent verifier for M31's straight-line certificates (*.slp), python-flint only.

Checks, from the text file and the raw dump alone:
  RAW    the dump has the recorded sha256; its polynomials are e_0 .. e_(m-1)
  GEN    extra generators (equations of a parameter locus) are taken as given
  STEP   C := sum_j m_j e_j by exact multiplication; d := DIV must be a product of powers of the declared GUARDs times a
         non-zero rational; e_k := C / d with the division checked by multiplying back (e_k * d == C)
  CLAIM  e_k == P exactly
Consequence: every e_k vanishes at every common zero of the RAW and GEN polynomials where no GUARD vanishes.
usage: slp_verify.py <file.slp> [--quiet]"""
import sys, os, re, json, hashlib
sys.set_int_max_str_digits(0)
from flint import fmpq_mpoly_ctx, fmpq, Ordering

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def parse(s, ctx, ix):
    nv = len(ix)
    d = {}
    for t in re.findall(r'[+-]?[^+-]+', s.replace(' ', '')):
        sg = 1
        if t[0] in '+-':
            sg = -1 if t[0] == '-' else 1
            t = t[1:]
        co = fmpq(sg); mon = [0] * nv
        for fac in t.split('*'):
            if fac[0].isdigit():
                if '/' in fac:
                    a, b = fac.split('/'); co = co * fmpq(int(a), int(b))
                else:
                    co = co * int(fac)
            elif '^' in fac:
                v, e = fac.split('^'); mon[ix[v]] += int(e)
            else:
                mon[ix[fac]] += 1
        mon = tuple(mon)
        d[mon] = d[mon] + co if mon in d else co
    return ctx.from_dict(d)


def verify(path, quiet=False):
    names = None; el = {}; guards = []; claims = []; ngen = 0
    cur = None
    nstep = 0
    def close():
        nonlocal cur, nstep
        if cur is None:
            return
        k, d, terms = cur
        C = ctx.from_dict({})
        for j, m in terms:
            assert j in el and j < k, 'step %d uses an undefined element %d' % (k, j)
            C = C + m * el[j]
        # the divisor must be a unit of the chart: rational * product of guards
        dd = d
        for u in guards:
            while True:
                q, r = divmod(dd, u)
                if r.is_zero() and not q.is_zero():
                    dd = q
                else:
                    break
        assert dd.is_constant() and not dd.is_zero(), 'step %d: divisor is not a product of guards' % k
        q, r = divmod(C, d)
        assert r.is_zero() and (q * d - C).is_zero(), 'step %d: division not exact' % k
        el[k] = q
        nstep += 1
        cur = None
    with open(path) as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line:
                continue
            tag, _, rest = line.partition(' ')
            if tag == 'RING':
                names = rest.split(',')
                ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
                ix = {n: i for i, n in enumerate(names)}
            elif tag == 'RAW':
                rp, sha = rest.split(' ')
                full = os.path.join(ROOT, rp)
                with open(full, 'rb') as f2:
                    data = f2.read()
                assert hashlib.sha256(data).hexdigest() == sha, 'raw dump changed'
                dj = json.loads(data)
                rn = dj['names']
                for i, (st, lab, dd) in enumerate(dj['conds']):
                    pd = {}
                    for key, v in dd.items():
                        ex = [int(e) for e in key.split(',')]
                        mon = [0] * len(names)
                        for n, e in zip(rn, ex):
                            mon[ix[n]] = e
                        a = v.split('/')
                        pd[tuple(mon)] = fmpq(int(a[0]), int(a[1]) if len(a) > 1 else 1)
                    el[i] = ctx.from_dict(pd)
                nraw = len(dj['conds'])
            elif tag == 'GUARD':
                guards.append(parse(rest, ctx, ix))
            elif tag == 'GEN':
                close()
                k, _, ps = rest.partition(' ')
                el[int(k)] = parse(ps, ctx, ix)
                ngen += 1
            elif tag == 'STEP':
                close()
                k, _, ps = rest.partition(' DIV ')
                cur = (int(k), parse(ps, ctx, ix), [])
            elif tag == 'T':
                j, _, ps = rest.partition(' ')
                cur[2].append((int(j), parse(ps, ctx, ix)))
            elif tag == 'CLAIM':
                close()
                k, _, ps = rest.partition(' ')
                f = parse(ps, ctx, ix)
                assert (el[int(k)] - f).is_zero(), 'claim on element %s fails' % k
                claims.append((int(k), f))
            elif tag == 'NOTE':
                pass
            else:
                raise ValueError('unknown line: ' + line[:60])
    close()
    if not quiet:
        print('%s: %d raw, %d steps verified, guards [%s]' % (os.path.basename(path), nraw, nstep, '; '.join(str(u) for u in guards)))
        for k, f in claims:
            c, fa = f.factor()
            print('   CLAIM e_%d = %s * %s' % (k, c, ' * '.join('(%s)%s' % (q, '^%d' % e if e > 1 else '') for q, e in fa)))
        print('SLP VERIFIED: every claimed polynomial vanishes on the common zeros of the raw conditions%s where no guard vanishes'
              % (' and of the GEN equations' if ngen else ''))
    return claims, guards, names


if __name__ == '__main__':
    for p in sys.argv[1:]:
        if not p.startswith('--'):
            verify(p, quiet='--quiet' in sys.argv)
