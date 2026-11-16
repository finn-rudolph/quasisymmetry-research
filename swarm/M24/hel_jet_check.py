"""M24: is the chi-part of every stage-L W-line jet (W = 0 along the symmetry line, strain != 0, second jet on the
hypersurface a h^2 = k (r - h)) the jet of the HELICOID function determined by its second jet (h, k)?

Helicoid function in X27's normal form at the origin (B0 = e_z, l = x-axis, Hess chi = [[0,h,k],[h,0,0],[k,0,0]], k != 0):
    R0 = -k/(h^2+k^2),  p = d/R0,  q = c,  p^2 = k^2/(h^2+k^2),  q^2 = h^2/(h^2+k^2),  p q = h R0,
    chi_hel = d atan(w/(x+R0)) + c (p y + q z),     w = -q y + p z
(axis through (-R0,0,0) with direction (0,p,q)).  Its Taylor coefficients are rational in (h, k).

The script builds M22's W-line model (X29's exact exporter + [x^j] d_y G(x,0,0) = 0), computes a Groebner basis mod p
(msolve), takes random points of the (linear) variety, reconstructs chi mod p and compares it degree by degree with
the Taylor polynomial of chi_hel.
Usage: swarm/sw run M24 swarm/M24/hel_jet_check.py <stage> a,h,k,r,t <prime> [npoints]
"""
import sys, subprocess, random, re
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel
from model import constant_eliminate
from wline_model import chi_coeffs, dyG_series
from line_model import poly_str, write_ms
from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx, fmpq

CORES = '16-19'


def helicoid_taylor(h, k, N):
    """Taylor polynomial of chi_hel to degree N as dict exponent -> Fraction (exact)."""
    h = Fraction(h); k = Fraction(k)
    n2 = h * h + k * k
    R0 = -k / n2
    p2 = k * k / n2; q2 = h * h / n2; pq = h * R0
    C = fmpq_mpoly_ctx.get(['x', 'y', 'z'], 'degrevlex')
    x, y, z = C.gens()
    Q = lambda f: fmpq(f.numerator, f.denominator)

    def trunc(f):
        return C.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= N})
    # d*w = R0 (-pq y + p2 z);  w^2 = q2 y^2 - 2 pq y z + p2 z^2;  c (p y + q z) = pq y + q2 z
    dw = Q(R0) * (-Q(pq) * y + Q(p2) * z)
    w2 = Q(q2) * y * y - 2 * Q(pq) * y * z + Q(p2) * z * z
    lin = Q(pq) * y + Q(q2) * z
    # 1/(x+R0) = (1/R0) sum (-x/R0)^j
    inv = C.constant(0); term = C.constant(Q(1 / R0))
    for j in range(N + 1):
        inv += term; term = trunc(term * (-x) * Q(1 / R0))
    # atan(w/X)*d = sum_j (-1)^j dw * w2^j * inv^(2j+1)/(2j+1)
    out = lin; w2j = C.constant(1); invp = inv
    j = 0
    while 2 * j + 1 <= N:
        out += Q(Fraction((-1) ** j, 2 * j + 1)) * trunc(dw * trunc(w2j * invp))
        w2j = trunc(w2j * w2); invp = trunc(trunc(invp * inv) * inv); j += 1
    out = trunc(out)
    return {m: Fraction(int(c.p), int(c.q)) for m, c in out.to_dict().items()}


def main():
    L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
    npts = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    a, h, k, r, t = [Fraction(v) for v in pars]
    print('pars', pars, 'Phi = a h^2 - k (r - h) =', a * h * h - k * (r - h), ' 2s = r + t =', r + t)
    hel = helicoid_taylor(h, k, L)
    help = {m: c.numerator * pow(c.denominator, -1, prime) % prime for m, c in hel.items()}
    M = InvariantModel(L, pars, prime=prime)
    C = M.ctx; names = list(M.names)
    for lev in range(3, L + 1):
        M.step(lev, False)
        M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
        M.eqs, M.X, _ = constant_eliminate(M.eqs, M.X, C, [], [], [])
    eqs = [e for e in M.eqs if e]
    if any(e.is_constant() for e in eqs):
        print('UNIT (constant equation)'); return
    active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    vs = [names[j] for j in active][::-1]
    Path('swarm/M24/runs').mkdir(exist_ok=True)
    src = 'swarm/M24/runs/hel_tmp_%s.ms' % '_'.join(pars).replace('/', 'o')
    write_ms(src, vs, prime, [poly_str(e, names) for e in eqs])
    subprocess.run(['taskset', '-c', CORES, 'timeout', '300', 'msolve', '-f', src, '-o', src + '.out', '-t', '4', '-g', '2'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    body = ''.join(l for l in Path(src + '.out').read_text().splitlines() if not l.startswith('#')).strip()
    Path(src).unlink(); Path(src + '.out').unlink()
    polys = [q.strip() for q in body.lstrip('[').rstrip(':').rstrip(']').split(',') if q.strip()]
    print('stage', L, 'active', vs[::-1], 'GB elements', len(polys))
    if polys == ['1']:
        print('UNIT ideal: no jets'); return

    def parse(q):
        out = []
        for term in q.replace('-', '+-').split('+'):
            if not term:
                continue
            c = 1; mon = {}
            for f in term.split('*'):
                if re.fullmatch(r'-?\d+', f):
                    c = c * int(f) % prime
                else:
                    v, e = f.split('^'); mon[v] = int(e)
            out.append((c, mon))
        return out
    gb = [parse(q) for q in polys]
    for q in polys:
        print('   GB:', q[:150])
    if not all(sum(t[0][1].values()) == 1 for t in gb):
        print('GB not linear in its leading terms; stop'); return
    rng = random.Random(11)
    for trial in range(npts):
        val = {n: rng.randrange(1, prime) for n in names}
        for terms in gb:
            (lc, lmon) = terms[0]
            v = list(lmon)[0]; s = 0
            for c, mon in terms[1:]:
                tt = c
                for w, e in mon.items():
                    tt = tt * pow(val[w], e, prime) % prime
                s = (s + tt) % prime
            val[v] = (-s) * pow(lc, -1, prime) % prime
        point = [val[n] for n in names]
        assert all(int(e(*point)) == 0 for e in eqs), 'point not on the variety'
        Xv = [int(f(*point)) if f else 0 for f in M.X]

        class Num:
            pass
        P3 = nmod_mpoly_ctx.get(['x', 'y', 'z'], prime, 'degrevlex')
        Nn = Num(); Nn.S = M.S; Nn.X = [P3.constant(v) for v in Xv]; Nn.ctx = P3; Nn.scalar = M.scalar
        chi = chi_coeffs(Nn, L)
        chid = {m: int(c.coefficient(0)) if c else 0 for m, c in chi.items()}
        agree = {}
        for deg in range(1, L + 1):
            keys = set(m for m in chid if sum(m) == deg) | set(m for m in help if sum(m) == deg)
            agree[deg] = all((chid.get(m, 0) - help.get(m, 0)) % prime == 0 for m in keys)
        S = M.S; R = S.R
        ux_y = uy_x = 0
        for j, col in enumerate(S.cols):
            if col[0] == 'u' and col[1] == 2:
                m = R.mons[col[3]]
                if col[2] == 0 and m == (0, 1, 0): ux_y = Xv[j]
                if col[2] == 1 and m == (1, 0, 0): uy_x = Xv[j]
        first_bad = next((d for d in range(1, L + 1) if not agree[d]), None)
        print(f'point {trial}: chi == helicoid Taylor polynomial in degrees:',
              [d for d in range(1, L + 1) if agree[d]], '; first disagreement at degree', first_bad,
              '; 2*strain =', (ux_y + uy_x) % prime)


if __name__ == '__main__':
    main()
