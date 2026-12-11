"""Referee's independent rebuild of the X128 rows S, F, W, A, B in the Euler-jet alphabet.

Sources: field.txt and rows_jet.txt of swarm/M146/attach/rows (tied to the Lean tables by tables.py and
jet_link.sing).  No lane code is imported.

Localized evaluation: every source variable is sent to a fraction N / (c^kc d^kd t^kt) with N a
polynomial in the alphabet and c, d the chart polynomials; the images of a source monomial are
multiplied, grouped by denominator, and brought to one common denominator.  No assumption on the sign
of the net c, d powers is made.  The result is compared with the lane's tables rows_<chart>.json:
lane_row * c^Kc d^Kd t^Kt == (t * row numerator), exactly.

Jets: c r_j and d s_j are computed by the twisted recurrences (Lean `twistC`, `twistD`):
  c r_1 = Dc - sigma c,  c r_{j+1} = D(c r_j) - sigma (c r_j);  d s_{j+1} = D(d s_j) + sigma (d s_j),
which follow from Dc = c (u + sigma), Dd = d (v - sigma) and r_{j+1} = D r_j + u r_j.
"""
import json, sys, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import CONSTS, SRCVARS, SCTX, text_poly, laurent_normal

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
NJ = 6                                       # letters up to index 6, to detect over-differentiation
ALPH = ['t', 'x', 'x1'] + ['l%d' % j for j in range(NJ + 1)] + ['p%d' % j for j in range(NJ + 1)] + CONSTS
K = fmpq_mpoly_ctx.get(tuple(ALPH))
G = dict(zip(ALPH, K.gens()))
half = fmpq(1, 2)


def chart_data(chart):
    t, x, l0, p0, dl, h = (G[n] for n in ['t', 'x', 'l0', 'p0', 'dl', 'hF'])
    s = x - l0 * half                        # c + d = x - l/2
    if chart == 'Z':                         # p = z = 2(c-d) + dl t/2
        c = s * half + p0 * fmpq(1, 4) - dl * t * fmpq(1, 8)
        d = s - c
    elif chart == 'C':
        c = p0; d = s - p0
    elif chart == 'D':
        d = p0; c = s - p0
    z = 2 * (c - d) + dl * t * half
    sigma = dl * t + 2 * (c - d)
    slope = h - x * x - dl * t * z * half    # Dx
    if chart == 'Z':
        assert z == p0
    return c, d, z, sigma, slope


def make_D(slope):
    rate = {'t': -G['l0'] * G['t'], 'x': slope}
    for k in 'lp':
        for j in range(NJ):
            rate[k + str(j)] = -half * G['l0'] * G[k + str(j + 1)]

    def D(f):
        for n in ['x1', 'l%d' % NJ, 'p%d' % NJ]:
            assert f.derivative(ALPH.index(n)) == 0, 'differentiating ' + n
        out = K.from_dict({})
        for n, r in rate.items():
            df = f.derivative(ALPH.index(n))
            if df != 0:
                out += df * r
        return out
    return D


def images(chart):
    """Source variable -> (numerator, (kc, kd, kt))."""
    c, d, z, sigma, slope = chart_data(chart)
    D = make_D(slope)
    U = [c]
    Hh = [d]
    for j in range(1, 6):
        U.append(D(U[-1]) - sigma * U[-1])
        Hh.append(D(Hh[-1]) + sigma * Hh[-1])
    one = K.from_dict({(0,) * len(ALPH): fmpq(1)})
    im = {'t': (G['t'], (0, 0, 0)), 'ti': (one, (0, 0, 1)),
          'c': (c, (0, 0, 0)), 'ci': (one, (1, 0, 0)),
          'd': (d, (0, 0, 0)), 'di': (one, (0, 1, 0)),
          'a': (G['x'] - G['dl'] * G['t'] * half, (0, 0, 0)),
          'u': (U[1], (1, 0, 0)), 'v': (Hh[1], (0, 1, 0)),
          'e': ((d * U[2] - c * Hh[2]) * half, (1, 1, 0))}      # e = (r2 - s2)/2
    for j in range(2, 6):
        im['r%d' % j] = (U[j], (1, 0, 0))
        im['s%d' % j] = (Hh[j], (0, 1, 0))
    for k in CONSTS:
        im[k] = (G[k], (0, 0, 0))
    return im, (c, d, z, sigma, slope)


def evaluate(src, im, cd):
    """src: polynomial in SRCVARS.  Return (N, (Kc, Kd, Kt)) with src = N / (c^Kc d^Kd t^Kt)."""
    c, d = cd
    names = SCTX.names()
    groups = {}
    powcache = {}

    def pw(n, k):
        key = (n, k)
        if key not in powcache:
            powcache[key] = im[n][0] ** k
        return powcache[key]
    for e, cf in src.terms():
        num = K.from_dict({(0,) * len(ALPH): cf})
        den = [0, 0, 0]
        for n, k in zip(names, e):
            k = int(k)
            if not k:
                continue
            if n.startswith('r') and n not in im or n.startswith('s') and n not in im:
                raise ValueError(n)
            num = num * pw(n, k)
            for i in range(3):
                den[i] += k * im[n][1][i]
        key = tuple(den)
        groups[key] = groups.get(key, K.from_dict({})) + num
    Kc = max(k[0] for k in groups); Kd = max(k[1] for k in groups); Kt = max(k[2] for k in groups)
    total = K.from_dict({})
    for (kc, kd, kt), num in groups.items():
        if num == 0:
            continue
        total += num * c ** (Kc - kc) * d ** (Kd - kd) * G['t'] ** (Kt - kt)
    return total, (Kc, Kd, Kt)


def source_rows():
    """The five rows in source variables (before substitution), built here from the frozen sources."""
    g = dict(zip(SRCVARS, SCTX.gens()))
    A = text_poly('field.txt', 'A')
    E = text_poly('field.txt', 'D_e')
    t, c, d, u, v, dl = (g[n] for n in ['t', 'c', 'd', 'u', 'v', 'dl'])
    r2, s2, r3, s3 = g['r2'], g['s2'], g['r3'], g['s3']
    # eta = (r2 - s2)/2 ; D eta = (r3 - u r2 - s3 + v s2)/2
    eta = (r2 - s2) * half
    E_eta = E.compose(*[eta if n == 'e' else g[n] for n in SRCVARS], ctx=SCTX)
    assert A.derivative(SRCVARS.index('e')) == 0
    C3 = (r2 + s2) * half - A
    Gres = (r3 - u * r2 - s3 + v * s2) * half - E_eta
    beta = -2 * ((c - d) * g['ti'] - 64 * c * d * (c - d) + 20 * dl * c * d * t)
    R1 = text_poly('rows_jet.txt', 'R1_W12')
    R2 = text_poly('rows_jet.txt', 'R2_W21')
    return {'F': t * c * d * C3, 'W': t * (32 * c * d * Gres + beta * C3),
            'A': t * (R1 + t * R2), 'B': t * (R1 - t * R2)}


def decode_lane(chart):
    data = json.loads((LANE / f'rows_{chart}.json').read_text())
    names = data['jet_alphabet']
    n = len(names)
    out = {}
    for row, rec in data['rows'].items():
        terms = {}
        for num, code in rec['terms']:
            e = [0] * len(ALPH)
            while code:
                code -= 1
                e[ALPH.index(names[code % n])] += 1
                code //= n
            key = tuple(e)
            assert key not in terms
            terms[key] = fmpq(num, rec['one_over_scale'])
        out[row] = K.from_dict(terms)
    return out


def build(chart):
    im, (c, d, z, sigma, slope) = images(chart)
    src = source_rows()
    rows = {}
    if chart == 'Z':
        rows['S'] = (-G['l0'] * G['x1'] * half - slope, (0, 0, 0))
    for name, f in src.items():
        if chart != 'Z' and name == 'A':
            continue
        rows[name] = evaluate(f, im, (c, d))
    return rows, (c, d)


if __name__ == '__main__':
    t0 = time.time()
    out = {}
    for chart in 'ZCD':
        rows, (c, d) = build(chart)
        lane = decode_lane(chart)
        assert set(lane) == set(rows), (set(lane), set(rows))
        for name, (N, (Kc, Kd, Kt)) in rows.items():
            lhs = lane[name] * c ** Kc * d ** Kd * G['t'] ** Kt
            ok = (lhs == N)
            print(chart, name, 'denominator c^%d d^%d t^%d' % (Kc, Kd, Kt), 'lane terms', len(lane[name]),
                  'numerator terms', len(N), 'EQUAL' if ok else 'DIFFERENT', flush=True)
            assert ok
            for n in ['l6', 'p6']:
                assert lane[name].derivative(ALPH.index(n)) == 0
        out[chart] = {name: str(lane[name]) for name in rows}
    print('time %.1fs' % (time.time() - t0))
