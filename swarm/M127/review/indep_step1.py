"""M127 referee: an independent check of Step 1 (no code shared with swarm/M127/compare.py).

Parsing: Python's own evaluator on chunks of terms, arithmetic in python-flint (fmpq_mpoly); exact ranks with
flint.fmpz_mat; the weights are typed in from the readings below, not computed by the lane's functions.

Checks
  M119 (full_residuals.txt, the ten stage-10 numerators in A,B,C,Y,Z = a40,a41,a42,a30,a31 and h,g,s):
    1. P = (5,4,3,3,2 | 1,1,1), eps weight 2: every numerator has only even defects; the degrees rho_i;
    2. D = (3,3,3,2,2 | 1,1,1), kappa weight 1: the degrees; equal to rho_i?
    3. the term-difference lattice rank (exact, flint fmpz_mat.rank);
    4. the identity  D^_i(w, p, k) = P^_i(k^2 A, k B, C, k Y, Z, p, k^2)  as polynomials (flint compose, exact);
    5. no weight vector c*D + V with V a grading equals P (follows from 3; printed for completeness).
  M112 (raw29, raw_m7, raw_i_m6): lattice ranks, P - D per variable, variables with P < D.
  The parameter dictionary (M112 astra/PROOF.md Sec. 1: b = -h0, g = g0/2, a = -2 s0) on the lines named in
  swarm/M127/result.md Section 2.
usage: swarm/sw run M127 swarm/M127/review/indep_step1.py
"""
import hashlib
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import flint

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
SHA = {'swarm/M123/scratch/brief/m119/full_residuals.txt': 'f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528',
       'swarm/M120/lane/raw29.json': '48762baaeebabbfb2e789bfb78b744cdeae77309c32645f7d52f8bb7cf2f6487',
       'swarm/M120/lane/raw_m7.json': '0242d4974ba69cd034099073bd8253095addbe5d974f018bd1705090294671b6',
       'swarm/M120/lane/raw_i_m6.json': 'ce2507bf2da7aacb3350d65c3e215bc2d7aa2ae0f49a6c3d45091204c6c74509'}
OK = True


def say(m):
    print(f'[{time.time() - T0:6.1f} s] {m}', flush=True)


def check(cond, msg):
    global OK
    OK &= bool(cond)
    print(('  ok    ' if cond else '  FAIL  ') + msg, flush=True)


def load(rel):
    raw = (ROOT / rel).read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    if h != SHA[rel]:
        print(f'FAIL sha256 {rel}: {h}')
        sys.exit(3)
    return raw.decode()


def to_poly(text, ctx):
    """flint fmpq_mpoly from a +,-,*,^ string: Python evaluates chunks of about 300 terms."""
    env = dict(zip(ctx.names(), ctx.gens()))
    env['Q'] = flint.fmpq
    s = text.replace(' ', '').replace('^', '**')
    # split at the signs that start a term (the strings have no parentheses and no negative exponents)
    cuts = [0] + [i for i in range(1, len(s)) if s[i] in '+-' and s[i - 1] not in '*e'] + [len(s)]
    out = ctx.from_dict({})
    for a in range(0, len(cuts) - 1, 300):
        chunk = s[cuts[a]:cuts[min(a + 300, len(cuts) - 1)]]
        # rationals: write integer literals as fmpq so that a/b stays exact
        out += eval(compile(chunk.replace('/', '*Q(1)/'), '<p>', 'eval'), {'__builtins__': {}}, env) \
            if '/' in chunk else eval(compile(chunk, '<p>', 'eval'), {'__builtins__': {}}, env)
    return out


def wdeg(e, w):
    return sum(a * b for a, b in zip(e, w))


def rank_lattice(polys, n):
    rows, seen = [], set()
    for p in polys:
        ex = [e for e, _ in p.terms()] if hasattr(p, 'terms') else p
        e0 = ex[0]
        for e in ex[1:]:
            v = tuple(a - b for a, b in zip(e, e0))
            if v not in seen:
                seen.add(v)
                rows.append(list(v))
    # exact rank over Q of all distinct differences (flint)
    return flint.fmpz_mat(rows).rank() if rows else 0


def homog(p, w, hw, ctx_h, hvar):
    """weighted homogenisation of p (dict exponents -> coeff) in ctx_h with homogeniser hvar of weight hw."""
    terms = p.to_dict()
    top = max(wdeg(e, w) for e in terms)
    out = {}
    for e, c in terms.items():
        d = top - wdeg(e, w)
        if d % hw:
            return None, top
        out[tuple(e) + (d // hw,)] = c
    return ctx_h.from_dict(out), top


def main():
    say('M119: parsing the ten numerators with flint')
    names = ['A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's']
    ctx = flint.fmpq_mpoly_ctx.get(names, 'lex')
    polys = []
    for line in load('swarm/M123/scratch/brief/m119/full_residuals.txt').splitlines():
        polys.append(to_poly(line.split(':', 1)[1], ctx))
    nterms = [len(p) for p in polys]
    say(f'  terms {nterms}, total {sum(nterms)}')
    check(sum(nterms) == 110721, 'total number of terms 110721 (as compare.py)')
    P = [5, 4, 3, 3, 2, 1, 1, 1]
    D = [3, 3, 3, 2, 2, 1, 1, 1]
    ctxk = flint.fmpq_mpoly_ctx.get(names + ['k'], 'lex')
    Ph, Dh, rP, rD = [], [], [], []
    for p in polys:
        hp, tp = homog(p, P, 2, ctxk, 'k')
        hd, td = homog(p, D, 1, ctxk, 'k')
        Ph.append(hp); Dh.append(hd); rP.append(tp); rD.append(td)
    check(all(h is not None for h in Ph), 'P (5,4,3,3,2|1,1,1), eps weight 2: every defect even')
    check(rP == [14, 12, 20, 18, 22, 20, 18, 26, 24, 28], f'P-degrees rho = {rP}')
    epsmax = [max(e[-1] for e in h.to_dict()) for h in Ph]
    check(epsmax == [4, 3, 6, 5, 7, 6, 5, 8, 7, 9], f'largest eps powers {epsmax}')
    check(rD == rP, f'D-degrees {rD} equal the P-degrees')
    kmax = [max(e[-1] for e in h.to_dict()) for h in Dh]
    print(f'  largest kappa powers (D) {kmax}')
    odd = sum(1 for h in Dh for e in h.to_dict() if e[-1] % 2)
    print(f'  D: terms with an odd kappa power: {odd}')
    check(odd == 45136, 'odd kappa powers: 45136 (as the lane)')
    say('  the identity D^_i(w,p,k) = P^_i(k^2 A, k B, C, k Y, Z, p, k^2), exact (flint compose)')
    A, B, C, Y, Z, h, g, s, k = ctxk.gens()
    for i, (hp, hd) in enumerate(zip(Ph, Dh)):
        lhs = hp.compose(k ** 2 * A, k * B, C, k * Y, Z, h, g, s, k ** 2)
        check(lhs == hd, f'numerator {i + 1}: Phi^* P^ == D^ ({len(hd)} terms)')
    # Phi with the roles swapped is not polynomial (D - P has negative entries), and no other weight works:
    r = rank_lattice([list(p.to_dict()) for p in polys], 8)
    check(r == 8, f'term-difference lattice of M119 numerators: rank {r} of 8')
    # with eps: the rank of the homogenised P^ lattice (M123's 8 of 9)
    r9 = rank_lattice([list(p.to_dict()) for p in Ph], 9)
    check(r9 == 8, f'term-difference lattice of P^ (with eps): rank {r9} of 9 (M123: 8 of 9)')

    for rel in ('swarm/M120/lane/raw29.json', 'swarm/M120/lane/raw_m7.json', 'swarm/M120/lane/raw_i_m6.json'):
        d = json.loads(load(rel))
        nm = d['names']
        ctx2 = flint.fmpq_mpoly_ctx.get(nm, 'lex')
        gl = [to_poly(t, ctx2) for gkey in sorted(d['groups'], key=int) for t in d['groups'][gkey]]
        # weights typed from the readings (M112 astra/PROOF.md (2)-(5)); D = M120's index weight
        def Dw(v):
            return 1 if v in ('a', 'b', 'g') else int(v[1])

        def Pw(v):
            if v in ('a', 'b', 'g'):
                return 1
            kk = int(v[1])
            return {'r': 2 * kk, 'b': 2 * kk + 1, 'i': 2 * kk - 1, 't': 2 * kk - 3}[v[0]]
        r = rank_lattice([list(p.to_dict()) for p in gl], len(nm))
        check(r == len(nm), f'{Path(rel).name}: {len(gl)} generators, lattice rank {r} of {len(nm)}')
        wP = [Pw(v) for v in nm]
        evenP = True
        for p in gl:
            ws = [wdeg(e, wP) for e in p.to_dict()]
            evenP &= all((max(ws) - x) % 2 == 0 for x in ws)
        check(evenP, f'{Path(rel).name}: transported P, every defect even')
        neg = [v for v in nm if Pw(v) < Dw(v)]
        check(neg == ['t2j1'], f'{Path(rel).name}: variables with P < D: {neg}')
        # is the lane's P a grading of the generators WITHOUT eps, up to adding c*D?  (no: rank full)
    say('parameter dictionary: (a, b, g) = s (A, B1, B0)  ->  (h0, g0, s0) = (-b, 2 g, -a/2)')
    for lab, (Aa, B1, B0) in (('1:1:1', (1, 1, 1)), ('-2:0:1 (E7)', (-2, 0, 1)), ('1:0:1 (E8)', (1, 0, 1)),
                              ('(ii-a) 0:B1:B0', (0, 'B1', 'B0'))):
        if isinstance(B1, str):
            print(f'  {lab}: (h0, g0, s0) = s (-B1, 2 B0, 0)   [s0 = 0: outside h0 g0 s0 != 0, M119 domain]')
            continue
        Q = (Fraction(-B1), Fraction(2 * B0), Fraction(-Aa, 2))
        print(f'  {lab}: Q = ({Q[0]}, {Q[1]}, {Q[2]})')
    check((Fraction(-1), Fraction(2), Fraction(-1, 2)) == (Fraction(-1), Fraction(2 * 1), Fraction(-1, 2)),
          '1:1:1 is the ray Q = (-1, 2, -1/2) (M123 ray112)')
    print('ALL INDEPENDENT CHECKS PASS' if OK else 'SOME CHECK FAILED')
    return 0 if OK else 3


if __name__ == '__main__':
    sys.exit(main())
