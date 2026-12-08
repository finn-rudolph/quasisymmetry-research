"""Referee engine for M158 (own code; shares nothing with the lane's engines 1, 2, 2c, 3).

Source: the statement's files (X88 export, swarm/M146/attach/rows/): field.txt (D_a, A, D_e) and rows_jet.txt
(R0..R7 in jet form).  The lane's engines read X64 C3.txt and X73 res_L45.json through X78's section or M157's
section; this one reads X88's reduction (section K = 1, Kb = 1/t, own solution of C3 for A and of W11 for D eta).

Chart at a curve place over t = 0 (four primaries, no derived quadrupole):
    T = sqrt(t),  x = a + dl*t/2,  l = -Dt/t,  c,  d   (all Puiseux series in T; c, d, l nonzero, x may be 0)
    the linear relation  Lin := l - 2x + 2c + 2d = 0  (from Dt = t(2(c+d-a) - dl t)) is kept as a row.
    D = -(l/2) theta,  theta = T d/dT.
For a primary P = T^(-o_P) * (unit series), put y_P = theta log P (-> -o_P) and q_jP = theta^(j-1) y_P (j >= 2, -> 0).
Then D P = -(l/2) P y_P, D y_P = -(l/2) q_2P, D q_jP = -(l/2) q_(j+1)P, D T = -(l/2) T.
u = Dc/c - sigma, v = Dd/d + sigma, sigma = dl t + 2(c - d); r_1 = u, r_2 = Du + u^2, r_(j+1) = D r_j + u r_j
(same for s with v).  eta = (r_2 - s_2)/2.
Rows:  Lin;  S (slope) = D(a) - D_a - (dl/2) t Lin  (= Dx - (hF - x^2 + beta t z));  C3 = (r_2 + s_2)/2 - A;
W11 = D(eta) - D_e;  R0..R7 of rows_jet.txt.
An element is a polynomial in T, x, l, c, d, the y's, q's and constants, with shifts (c^-sc d^-sd T^-sT).
"""
import re, sys, os, pickle, time
from fractions import Fraction
import flint

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ROWS = os.path.join(ROOT, 'swarm', 'M146', 'attach', 'rows')

CONSTS = ['dl', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
PRIM = ['x', 'l', 'c', 'd']
QMAX = 10
YV = ['y' + P for P in PRIM]
QV = ['q%d%s' % (j, P) for P in PRIM for j in range(2, QMAX + 1)]
TVARS = ['T'] + PRIM + YV + QV + CONSTS
TCTX = flint.fmpq_mpoly_ctx.get(tuple(TVARS), 'lex')
G = dict(zip(TVARS, TCTX.gens()))
IDX = {v: i for i, v in enumerate(TVARS)}

SVARS = ['a', 'c', 'd', 't', 'u', 'v', 'e'] + ['r%d' % j for j in range(2, 7)] + ['s%d' % j for j in range(2, 7)] + CONSTS
SCTX = flint.fmpq_mpoly_ctx.get(tuple(SVARS), 'lex')
SIDX = {v: i for i, v in enumerate(SVARS)}
INV = {'ci': 'c', 'di': 'd', 'ti': 't'}


def parse_file(path):
    txt = open(path).read()
    out = {}
    for m in re.finditer(r'poly\s+(\w+)\s*=\s*([^;]*);', txt):
        out[m.group(1)] = m.group(2).replace('\n', '').replace(' ', '')
    return out


def parse_poly(s):
    """Singular text -> list of (Fraction, {var: exp}) ; no parentheses in these files."""
    assert '(' not in s, s[:80]
    terms = []
    i = 0
    toks = re.findall(r'[+-]?[^+-]+', s)
    for tok in toks:
        sign = 1
        if tok[0] in '+-':
            sign = -1 if tok[0] == '-' else 1
            tok = tok[1:]
        coef = Fraction(sign)
        mon = {}
        for f in tok.split('*'):
            if re.fullmatch(r'\d+/\d+', f):
                p, q = f.split('/')
                coef *= Fraction(int(p), int(q))
            elif re.fullmatch(r'\d+', f):
                coef *= int(f)
            else:
                if '^' in f:
                    v, e = f.split('^')
                    e = int(e)
                else:
                    v, e = f, 1
                mon[v] = mon.get(v, 0) + e
        terms.append((coef, mon))
    return terms


def to_source(terms):
    """terms -> (source poly, shifts N_c, N_d, N_t) with c^N etc. multiplied in."""
    need = {'c': 0, 'd': 0, 't': 0}
    for coef, mon in terms:
        for iv, v in INV.items():
            e = mon.get(v, 0) - mon.get(iv, 0)
            need[v] = max(need[v], -e)
    dct = {}
    for coef, mon in terms:
        ex = [0] * len(SVARS)
        for v, e in mon.items():
            if v in INV:
                continue
            ex[SIDX[v]] += e
        for iv, v in INV.items():
            ex[SIDX[v]] += -mon.get(iv, 0) + need[v]
        ex[SIDX['c']] += 0
        key = tuple(ex)
        assert min(key) >= 0
        dct[key] = dct.get(key, 0) + flint.fmpq(coef.numerator, coef.denominator)
    return SCTX.from_dict(dct), need['c'], need['d'], need['t']


def Dp(P):
    """the curve derivation on a polynomial of the target ring (no shifts)."""
    if P == 0:
        return P
    acc = G['T'] * P.derivative(IDX['T'])
    for Pn in PRIM:
        acc += G['y' + Pn] * G[Pn] * P.derivative(IDX[Pn])
        acc += G['q2' + Pn] * P.derivative(IDX['y' + Pn])
        for j in range(2, QMAX + 1):
            dq = P.derivative(IDX['q%d%s' % (j, Pn)])
            if dq != 0:
                assert j < QMAX, 'QMAX too small'
                acc += G['q%d%s' % (j + 1, Pn)] * dq
    return -flint.fmpq(1, 2) * G['l'] * acc


class El:
    """poly * c^-sc * d^-sd * T^-sT"""
    __slots__ = ('p', 'sc', 'sd', 'sT')

    def __init__(self, p, sc=0, sd=0, sT=0):
        self.p, self.sc, self.sd, self.sT = p, sc, sd, sT

    def lift(self, sc, sd, sT):
        assert sc >= self.sc and sd >= self.sd and sT >= self.sT
        return self.p * G['c'] ** (sc - self.sc) * G['d'] ** (sd - self.sd) * G['T'] ** (sT - self.sT)

    def __add__(self, o):
        if not isinstance(o, El):
            o = El(TCTX.from_dict({}) + o)
        sc, sd, sT = max(self.sc, o.sc), max(self.sd, o.sd), max(self.sT, o.sT)
        return El(self.lift(sc, sd, sT) + o.lift(sc, sd, sT), sc, sd, sT)

    def __neg__(self):
        return El(-self.p, self.sc, self.sd, self.sT)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if isinstance(o, El):
            return El(self.p * o.p, self.sc + o.sc, self.sd + o.sd, self.sT + o.sT)
        return El(self.p * o, self.sc, self.sd, self.sT)

    __rmul__ = __mul__

    def D(self):
        # D(P c^-sc d^-sd T^-sT) = (DP - P (sc Dc/c + sd Dd/d + sT DT/T)) c^-sc ...
        P = self.p
        corr = -flint.fmpq(1, 2) * G['l'] * (self.sc * G['yc'] + self.sd * G['yd'] + self.sT)
        return El(Dp(P) - P * corr, self.sc, self.sd, self.sT)

    def groups(self):
        """{key (k, a, b, p, q): coefficient poly in y, q, consts}; key = T^k x^a l^b c^p d^q (k etc. after shifts)."""
        out = {}
        nT = len(TVARS)
        for ex, cf in self.p.to_dict().items():
            ex = tuple(int(e) for e in ex)
            key = (ex[0] - self.sT, ex[1], ex[2], ex[3] - self.sc, ex[4] - self.sd)
            rest = (0, 0, 0, 0, 0) + tuple(ex[5:])
            out.setdefault(key, {})[rest] = cf
        return {k: TCTX.from_dict(v) for k, v in out.items()}


_X88 = None


def x88_terms(name):
    """raw row `name` of X73/X64 in X88's section (swarm/X88/raw.py, ACCEPTED exporter; not the lane's code):
    jet form in t, c, d, a, u, v, r_j, s_j; delta -> dl; negative powers -> ti, ci, di."""
    global _X88
    if _X88 is None:
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X88'))
        import raw as _r
        _X88 = _r
    ch, terms = _X88.row(name)
    out = []
    for mon, co in terms:
        m = {}
        for k, e in mon:
            k = 'dl' if k == 'delta' else k
            if k in ('t', 'c', 'd') and e < 0:
                m[k + 'i'] = -e
            else:
                m[k] = e
        out.append((Fraction(int(co.p), int(co.q)), m))
    return ch, out


def build(chart='xz', rows=('Lin', 'S', 'C3', 'W11', 'R1_W12', 'R2_W21'), verbose=True):
    """chart 'xz': x a primary; 'z': x == 0 (then a = -dl t/2)."""
    t0 = time.time()
    T, x, l, c, d = G['T'], G['x'], G['l'], G['c'], G['d']
    dl = G['dl']
    if chart == 'z':
        x = TCTX.from_dict({})
    t = T ** 2
    a = x - dl * t / 2
    sigma = dl * t + 2 * (c - d)
    u = -l * G['yc'] / 2 - sigma
    v = -l * G['yd'] / 2 + sigma
    r = {1: El(u)}
    s = {1: El(v)}
    r[2] = r[1].D() + r[1] * r[1]
    s[2] = s[1].D() + s[1] * s[1]
    for j in range(2, 6):
        r[j + 1] = r[j].D() + r[1] * r[j]
        s[j + 1] = s[j].D() + s[1] * s[j]
    eta = (r[2] - s[2]) * flint.fmpq(1, 2)
    for j in r:
        assert r[j].sc == r[j].sd == r[j].sT == 0
    sub = {'a': a, 'c': c, 'd': d, 't': t, 'u': u, 'v': v, 'e': eta.p}
    for j in range(2, 7):
        sub['r%d' % j] = r[j].p
        sub['s%d' % j] = s[j].p
    for k in CONSTS:
        sub[k] = G[k]
    args = [sub[v_] for v_ in SVARS]

    def compose(text):
        P, Nc, Nd, Nt = to_source(parse_poly(text))
        return El(P.compose(*args, ctx=TCTX), Nc, Nd, 2 * Nt)

    fld = parse_file(os.path.join(ROWS, 'field.txt'))
    jet = parse_file(os.path.join(ROWS, 'rows_jet.txt'))
    out = {}
    Lin = El(l - 2 * x + 2 * c + 2 * d)
    if 'Lin' in rows:
        out['Lin'] = Lin
    if 'S' in rows:
        if chart == 'z':
            Dx = TCTX.from_dict({})
        Da = El(Dp(a))
        S = Da - compose(fld['D_a']) - Lin * (dl * t / 2)
        out['S'] = S
    if 'Sfield' in rows:
        out['Sfield'] = El(Dp(a)) - compose(fld['D_a'])
    if 'C3' in rows:
        out['C3'] = (r[2] + s[2]) * flint.fmpq(1, 2) - compose(fld['A'])
    if 'W11' in rows:
        out['W11'] = eta.D() - compose(fld['D_e'])
    def compose_terms(terms):
        P, Nc, Nd, Nt = to_source(terms)
        return El(P.compose(*args, ctx=TCTX), Nc, Nd, 2 * Nt)

    raw = {}
    for name in rows:
        if name.startswith('R') and name in jet:
            out[name] = compose(jet[name])
        if name.startswith('x') and not name.startswith('x+'):
            out[name] = compose_terms(x88_terms(name[1:])[1])
        if name.startswith('P'):
            # polarized combinations: P<sign><s>  =  W12 + sign * t^s * W21 (X88 section)
            if 'W12' not in raw:
                raw['W12'] = compose_terms(x88_terms('L5_W12')[1])
                raw['W21'] = compose_terms(x88_terms('L5_W21')[1])
            sign = 1 if name[1] == '+' else -1
            sp_ = int(name[2:])
            tw = El(TCTX.from_dict({}) + 1, 0, 0, -2 * sp_) if sp_ < 0 else None
            if sp_ >= 0:
                out[name] = raw['W12'] + raw['W21'] * (T ** (2 * sp_)) * sign
            else:
                out[name] = raw['W12'] * (T ** (-2 * sp_)) + raw['W21'] * sign
        if verbose:
            print('  built', name, 'terms', len(out[name].p) if name in out else None,
                  '%.1fs' % (time.time() - t0), flush=True)
    return out


if __name__ == '__main__':
    chart = sys.argv[1] if len(sys.argv) > 1 else 'xz'
    rows = sys.argv[2].split(',') if len(sys.argv) > 2 else ['Lin', 'S', 'C3', 'W11', 'R1_W12', 'R2_W21']
    out = build(chart, rows)
    res = {}
    for name, el in out.items():
        g = el.groups()
        res[name] = {k: v.to_dict() for k, v in g.items()}
        print(name, 'keys', len(g), flush=True)
    os.makedirs(os.path.join(ROOT, 'scratch', 'M158ref'), exist_ok=True)
    fn = os.path.join(ROOT, 'scratch', 'M158ref', 'groups_%s_%s.pkl' % (chart, '_'.join(rows)))
    with open(fn, 'wb') as f:
        pickle.dump({'vars': TVARS, 'groups': res}, f)
    print('wrote', fn)
