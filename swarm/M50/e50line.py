"""M50 step 3, part 1: e50 conditions of (AX)(i), stage <= 10, on the line p = base + t * dir over Q[t] (t symbolic).

Exporter: e50.Exporter (independent of qexp).  c-jet elimination here is fraction-free over Q[t]: at stage w the top
c-jets enter linearly with a parameter-only matrix A_w (checked); pivot rows P by rank at a random t;
Delta = det A_P (factored: must be a constant times a product of the guard polynomials h0(t), g0(t), s0(t));
conditions = Delta * b_r - A_r adj(A_P) b_P (r not in P), solved c = -adj(A_P) b_P / Delta, substituted into the later
rows fraction-free (homogenised with Delta).  Guard factors h0(t), g0(t), s0(t) and the rational content are divided out.
Writes runs/line_<tag>.sing (Singular ideal + stage vector) and runs/line_<tag>.json (polys as dicts).

usage: e50line.py [base=1,-2,3/2] [dir=2,3,5]
"""
import sys, os, json, time, random
from fractions import Fraction
import flint
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e50 import Exporter, cjet_names, cjet_stage

HERE = os.path.dirname(os.path.abspath(__file__))


def primitive(f):
    if f.is_zero():
        return f
    den = flint.fmpz(1); num = flint.fmpz(0)
    for co in f.coeffs():
        den = den.lcm(co.q)
    for co in f.coeffs():
        num = num.gcd(co.p * (den // co.q))
    f = f * flint.fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    acc = None
    for j in range(n):
        if M[0][j].is_zero():
            continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * det(minor)
        if j % 2:
            term = -term
        acc = term if acc is None else acc + term
    return acc if acc is not None else M[0][0] * 0


def adjugate(M):
    n = len(M)
    if n == 1:
        return [[M[0][0] * 0 + 1]]
    adj = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [row[:i] + row[i + 1:] for k, row in enumerate(M) if k != j]
            d = det(minor)
            adj[i][j] = -d if (i + j) % 2 else d
    return adj


class Line:
    def __init__(self, base, d, L=10, verbose=True):
        if base == 'sym':                              # (h0, g0, s0) symbolic
            self.E = E = Exporter(L, point='sym', verbose=verbose)
            self.params = ['h0', 'g0', 's0']
        else:
            self.E = E = Exporter(L, line=(base, d), verbose=verbose)
            self.params = ['t']
        self.base, self.dir = base, d
        self.pix = [E.ix[n] for n in self.params]
        self.guards = [E.h0, E.g0, E.s0]
        self.verbose = verbose

    def param_only(self, f):
        return all(dg <= 0 for i, dg in enumerate(f.degrees()) if i not in self.pix)

    def strip(self, f):
        if f.is_zero():
            return f
        for q in self.guards:
            while True:
                quo, rem = divmod(f, q)
                if not rem.is_zero():
                    break
                f = quo
        return primitive(f)

    def guard_exponents(self, c):
        """c a non-zero polynomial in t only: return (const, [e_h, e_g, e_s]) if c = const * h0^a g0^b s0^c, else None"""
        e = []
        for q in self.guards:
            k = 0
            while True:
                quo, rem = divmod(c, q)
                if not rem.is_zero():
                    break
                c, k = quo, k + 1
            e.append(k)
        if not c.is_constant():
            return None
        return c.leading_coefficient(), e

    def ff_subst(self, f, names, nums, Delta):
        E = self.E
        idx = [E.ix[n] for n in names]
        dg = f.degrees()
        if all(dg[i] <= 0 for i in idx):
            return f
        parts = {}
        for mon, co in f.to_dict().items():
            e = sum(mon[i] for i in idx)
            parts.setdefault(e, {})[mon] = co
        dtot = max(parts)
        acc = E.zero
        imgs = list(E.ctx.gens())
        for n, N in zip(names, nums):
            imgs[E.ix[n]] = N
        for e, dct in parts.items():
            part = E.ctx.from_dict(dct)
            if dtot - e:
                part = part * Delta ** (dtot - e)
            acc = acc + part
        return acc.compose(*imgs)

    def run(self):
        E = self.E
        t0 = time.time()
        raw = E.raw()
        if self.verbose:
            print('raw rows %s, %.1fs' % ({w: len(r) for w, r in raw.items()}, time.time() - t0), flush=True)
        cj = cjet_names(E.L)
        solved = []
        conds = {}
        self.deltas = {}
        rng = random.Random(5)
        for w in range(5, E.L + 1):
            labs = [lab for lab, f in raw[w]]
            rows = [f for lab, f in raw[w]]
            for names, nums, Delta in solved:
                rows = [self.strip(self.ff_subst(f, names, nums, Delta)) for f in rows]
            keep = [i for i, f in enumerate(rows) if not f.is_zero()]
            labs, rows = [labs[i] for i in keep], [rows[i] for i in keep]
            top = [n for n in cj if cjet_stage(n) == w]
            A = [[f.derivative(E.ix[n]) for n in top] for f in rows]
            for r, f in enumerate(rows):
                for j, n in enumerate(top):
                    assert self.param_only(A[r][j]), 'non-parameter coefficient of %s in %s' % (n, labs[r])
            b = []
            for r, f in enumerate(rows):
                br = f
                for j, n in enumerate(top):
                    br = br - A[r][j] * E.gen[n]
                assert all(br.degrees()[E.ix[n]] <= 0 for n in cj), 'c-jets left in b'
                b.append(br)
            # pivot rows by rank at a random rational t
            tvs = {n: Fraction(rng.randint(10, 10 ** 6), rng.randint(10, 10 ** 6)) for n in self.params}
            sub = {n: flint.fmpq(v.numerator, v.denominator) for n, v in tvs.items()}
            ev = lambda c: (c.subs(sub).leading_coefficient() if not c.is_zero() else flint.fmpq(0))
            Anum = [[ev(c) for c in row] for row in A]
            P, rk = [], 0
            for r in range(len(rows)):
                cand = P + [r]
                M = flint.fmpq_mat([Anum[i] for i in cand])
                if M.rank() > rk:
                    P, rk = cand, rk + 1
                if rk == len(top):
                    break
            assert rk == len(top), 'stage %d: c-jet matrix rank %d < %d' % (w, rk, len(top))
            AP = [A[i] for i in P]
            Delta = det(AP)
            ge = self.guard_exponents(Delta)
            assert ge is not None, 'stage %d: Delta not a guard monomial' % w
            self.deltas[w] = (str(ge[0]), ge[1])
            adj = adjugate(AP)
            bP = [b[i] for i in P]
            nums = []
            for i in range(len(top)):
                acc = E.zero
                for j in range(len(top)):
                    acc = acc - adj[i][j] * bP[j]
                nums.append(acc)
            out = []
            for r in range(len(rows)):
                if r in P:
                    continue
                acc = Delta * b[r]
                for i in range(len(top)):
                    if A[r][i].is_zero():
                        continue
                    acc = acc - A[r][i] * sum((adj[i][j] * bP[j] for j in range(len(top))), E.zero)
                acc = self.strip(acc)
                if not acc.is_zero():
                    out.append((labs[r], acc))
            conds[w] = out
            solved.append((top, nums, Delta))
            if self.verbose:
                print('stage %d: Delta = %s * h0^%d g0^%d s0^%d; %d conditions, terms %s, %.1fs' % (
                    w, ge[0], ge[1][0], ge[1][1], ge[1][2], len(out), [len(f) for l, f in out], time.time() - t0),
                    flush=True)
        self.conds = conds
        return conds

    def used_vars(self):
        E = self.E
        return [n for n in E.names if any(f.degrees()[E.ix[n]] > 0 for w in self.conds for l, f in self.conds[w])]


def sing_int_poly(f):
    """fmpq_mpoly (primitive, integer coefficients) -> Singular text"""
    s = str(f).replace(' ', '')
    assert '/' not in s
    return s


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'sym':
        base, d, tag = 'sym', None, 'sym'
    else:
        base = [Fraction(x) for x in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(',')]
        d = [Fraction(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '2,3,5').split(',')]
        tag = (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2') + '_' + (sys.argv[2] if len(sys.argv) > 2 else '2,3,5')
    tag = tag.replace(',', '_').replace('/', 'o').replace('-', 'm')
    LN = Line(base, d)
    conds = LN.run()
    E = LN.E
    used = LN.used_vars()
    print('variables used:', ' '.join(used))
    os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
    polys, st, labs = [], [], []
    for w in sorted(conds):
        for lab, f in conds[w]:
            polys.append(f); st.append(w); labs.append(lab)
    with open(os.path.join(HERE, 'runs', 'line_%s.sing' % tag), 'w') as fo:
        fo.write('// e50 conditions on the line %s + t*%s (stage <= 10), %d rows\n' % (base, d, len(polys)))
        fo.write('ideal RAW =\n' + ',\n'.join(sing_int_poly(f) for f in polys) + ';\n')
        fo.write('intvec ST = %s;\n' % ','.join(str(s) for s in st))
    json.dump({'names': E.names, 'base': str(base) if base == 'sym' else [str(x) for x in base],
               'dir': None if d is None else [str(x) for x in d], 'labels': labs,
               'stages': st, 'deltas': {str(k): v for k, v in LN.deltas.items()},
               'polys': [{','.join(map(str, m)): str(c) for m, c in f.to_dict().items()} for f in polys]},
              open(os.path.join(HERE, 'runs', 'line_%s.json.out' % tag), 'w'))
    print('rows', len(polys), 'stages', {w: st.count(w) for w in sorted(set(st))})
    print('done')
