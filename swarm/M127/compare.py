"""M127 step 1: are M120's kappa homogenisation and M123's hidden grading (eps = kappa^2) the same scaling?

Exact, on the existing exports only (no elimination). Standard library only.

Inputs (sha256 pinned):
  M119's ten stage-10 numerators (A,B,C,Y,Z) = (a40,a41,a42,a30,a31), parameters (h,g,s) = (h0,g0,s0):
      swarm/M123/scratch/brief/m119/full_residuals.txt                       f75c7748..
  M112's selected equations, parameters b = -h0, g = g0/2, a = -2 s0 (M112 PROOF.md Sec. 1-2), as exported for M120:
      swarm/M120/lane/raw29.json (stage 15, a = 0)                             48762baa..
      swarm/M120/lane/raw_m7.json (stage 17, a = 0)                            0242d497..
      swarm/M120/lane/raw_i_m6.json (stage 15, a kept)                         ce2507bf..

Both presentations use the same frame (M112 PROOF.md (2): B_0 = e_y, grad F = 2 e_x, chi_2 = xy + b xz;
M119 AX_COMPUTATION.md: chi = y + (xy - h xz) + ..). Each unknown is a Taylor coefficient of a known object:
  M119  a_kj = coefficient of x^p y^j z^(n-j) in chi_k   (p = 1 for even k, 0 for odd k; n = k - p)
  M112  r_k  = -(coefficient of x^k y in chi_(k+1)) + (lower data)       (PROOF.md (4))
        b_k  = coefficient of x^k in B_z on the x-axis = coefficient of x^k z in chi_(k+1)
        i_k  = coefficient of x^k in U_(k,z) on y = 0
        t_k1 = coefficient of x^(k-1) z in U_(k,x) on y = 0
Two one-parameter scalings of the coordinates, with the weight of a coefficient read off from the monomial:
  D (dilation, (x,y,z) -> lam (x,y,z), chi -> chi/lam): a coefficient of a degree-n part of chi has weight n - 1,
    of a degree-k part of B or U weight k.  This is M120's assignment (index j -> weight j, kappa = the curvature
    k of the axis, Table tab:dictionary row k).
  P (parabolic, (x,y,z) -> (mu^2 x, y, mu z), chi fixed): coefficient of x^a y^b z^c in chi: 2a + c; in U^x:
    2a + c - 2; in U^z: 2a + c - 1 (U chi = 1).  This is M123's assignment (M123 result.md Section 5).
Parameters have weight 1 in both; the homogeniser has weight 1 (kappa) in D and 2 (eps) in P.

Printed:
  1. the weights of every unknown in both gradings, from the monomial readings above;
  2. per system and grading: the homogenised degree of every generator, the largest homogeniser exponent and
     whether every defect is divisible by the homogeniser's weight (for P: eps = kappa^2 is an integer power);
  3. the rank of the term-difference lattice of the chart generators (no homogeniser): full rank means that no
     non-zero weight vector makes every generator quasi-homogeneous, so two homogenisations that agree on the
     parameters agree on the jets only if their weight vectors are equal;
  4. the verdict: D and P on the same coordinates.
usage: swarm/sw run M127 swarm/M127/compare.py   (from the repository root)
"""
import hashlib
import json
import re
import sys
import time
from fractions import Fraction
from pathlib import Path

T0 = time.time()
ROOT = Path(__file__).resolve().parents[2]
FILES = {
    'res': ('swarm/M123/scratch/brief/m119/full_residuals.txt',
            'f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528'),
    'raw29': ('swarm/M120/lane/raw29.json', '48762baaeebabbfb2e789bfb78b744cdeae77309c32645f7d52f8bb7cf2f6487'),
    'raw_m7': ('swarm/M120/lane/raw_m7.json', '0242d4974ba69cd034099073bd8253095addbe5d974f018bd1705090294671b6'),
    'raw_i_m6': ('swarm/M120/lane/raw_i_m6.json', 'ce2507bf2da7aacb3350d65c3e215bc2d7aa2ae0f49a6c3d45091204c6c74509'),
}


def say(msg):
    print(f'[{time.time() - T0:6.1f} s] {msg}', flush=True)


def read(key):
    path, sha = FILES[key]
    raw = (ROOT / path).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != sha:
        print(f'FAIL: {path} has sha256 {got}, expected {sha}')
        sys.exit(3)
    return raw.decode()


WORD = re.compile(r'([+-]?)([^+-]+)')


def parse(text, names):
    """list of (Fraction, exponent tuple) of a polynomial written with + - * ^ and rationals."""
    idx = {n: i for i, n in enumerate(names)}
    out = {}
    pos = 0
    text = text.replace(' ', '')
    for m in WORD.finditer(text):
        if m.start() != pos:
            raise ValueError('unparsed text')
        pos = m.end()
        c = Fraction(-1 if m.group(1) == '-' else 1)
        e = [0] * len(names)
        for f in m.group(2).split('*'):
            if f[0].isdigit():
                c *= Fraction(f)
            else:
                n, _, pw = f.partition('^')
                e[idx[n]] += int(pw or 1)
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    if pos != len(text):
        raise ValueError('unparsed tail')
    return [(c, e) for e, c in out.items() if c]


# ---- 1. weights from the monomial readings -------------------------------------------------------------------

def chi_P(a, b, c):
    return 2 * a + c


def m119_weights():
    """(A,B,C,Y,Z) = (a40,a41,a42,a30,a31); returns names, D, P, monomial text."""
    out = []
    for name, (k, j) in zip('ABCYZ', ((4, 0), (4, 1), (4, 2), (3, 0), (3, 1))):
        p = 1 if k % 2 == 0 else 0
        n = k - p
        a, b, c = p, j, n - j                                 # x^a y^b z^c in chi_k
        out.append((name, f'a{k}{j}', k - 1, chi_P(a, b, c), f'chi: x^{a} y^{b} z^{c}'))
    return out


def m112_weight(name):
    """(D, P, reading) of one of M112's variables."""
    if name in ('a', 'b', 'g'):
        return 1, 1, 'parameter'
    k = int(name[1])
    if name[0] == 'r':
        return k, chi_P(k, 1, 0), f'chi_{k + 1}: x^{k} y'
    if name[0] == 'b':
        return k, chi_P(k, 0, 1), f'chi_{k + 1}: x^{k} z (B_z on the x-axis)'
    if name[0] == 'i':
        return k, chi_P(k, 0, 0) - 1, f'U_{k},z: x^{k}'
    if name[0] == 't':
        return k, chi_P(k - 1, 0, 1) - 2, f'U_{k},x: x^{k - 1} z'
    raise ValueError(name)


# ---- 2. homogenisation ---------------------------------------------------------------------------------------

def homogenise(terms, w, hw):
    """degree, largest homogeniser exponent, all defects divisible by hw, eps-free degree attained by an eps term"""
    wts = [sum(a * b for a, b in zip(w, e)) for _, e in terms]
    top = max(wts)
    defects = [top - x for x in wts]
    ok = all(d % hw == 0 for d in defects)
    return top, max(defects) // hw if ok else max(defects) / hw, ok


# ---- 3. lattice rank -----------------------------------------------------------------------------------------

def lattice_rank(polys, n):
    """rank over Q of the differences of exponent vectors within each polynomial (stops at n)."""
    basis, piv = [], []
    seen = set()
    for terms in polys:
        e0 = terms[0][1]
        for _, e in terms[1:]:
            v = tuple(x - y for x, y in zip(e, e0))
            if v in seen:
                continue
            seen.add(v)
            v = [Fraction(x) for x in v]
            for b, p in zip(basis, piv):
                if v[p]:
                    f = v[p] / b[p]
                    v = [x - f * y for x, y in zip(v, b)]
            nz = next((i for i, x in enumerate(v) if x), None)
            if nz is not None:
                basis.append(v)
                piv.append(nz)
                if len(basis) == n:
                    return n
    return len(basis)


def main():
    ok_all = True
    # ---------------- M119 ----------------
    say('M119 stage-10 numerators (full_residuals.txt)')
    names = ['A', 'B', 'C', 'Y', 'Z', 'h', 'g', 's']
    polys = []
    for line in read('res').splitlines():
        head, body = line.split(':', 1)
        polys.append(parse(body, names))
    W = m119_weights()
    print('  unknown  coefficient  D (M120-type)  P (M123)  reading')
    for name, coef, d, p, txt in W:
        print(f'  {name:7s}  {coef:11s}  {d:13d}  {p:8d}  {txt}')
    dW = [x[2] for x in W] + [1, 1, 1]
    pW = [x[3] for x in W] + [1, 1, 1]
    assert pW[:5] == [5, 4, 3, 3, 2], 'P weights are not M123 nu = (5,4,3,3,2)'
    for lab, w, hw in (('P, eps weight 2', pW, 2), ('D, kappa weight 1', dW, 1)):
        rows = [homogenise(t, w, hw) for t in polys]
        dv = [r[0] for r in rows]
        hv = [r[1] for r in rows]
        par = all(r[2] for r in rows)
        print(f'  {lab}: degrees {dv}; largest homogeniser exponent {hv}; all defects divisible by {hw}: {par}')
        if lab.startswith('P'):
            ok_all &= par and dv == [14, 12, 20, 18, 22, 20, 18, 26, 24, 28]
    # kappa parity under D: defects mod 2 (is kappa^2 = eps possible there?)
    oddD = 0
    for t in polys:
        wts = [sum(a * b for a, b in zip(dW, e)) for _, e in t]
        oddD += sum(1 for x in wts if (max(wts) - x) % 2)
    print(f'  D: number of terms with an odd kappa exponent: {oddD} of {sum(len(t) for t in polys)}')
    tops = [(homogenise(t, pW, 2)[0], homogenise(t, dW, 1)[0]) for t in polys]
    same = all(a == b for a, b in tops)
    print(f'  P-degree = D-degree for every numerator: {same}; then, since P >= D on every variable, '
          f'D^_i(w, p, kappa) = P^_i(kappa^(P-D) w, p, kappa^2) exactly (Phi below)')
    ok_all &= same
    r = lattice_rank(polys, 8)
    print(f'  term-difference lattice of the chart numerators in (A,B,C,Y,Z,h,g,s): rank {r} of 8')
    ok_all &= r == 8
    diff = [p - d for p, d in zip(pW, dW)]
    print(f'  P - D on (A,B,C,Y,Z,h,g,s) (eps = kappa^2) = {diff}: '
          + ('ZERO: the two scalings agree' if not any(diff) else 'NON-ZERO: the scalings differ on the jets'))

    # ---------------- M112 ----------------
    for key in ('raw29', 'raw_m7', 'raw_i_m6'):
        d = json.loads(read(key))
        names = d['names']
        polys = [parse(t, names) for g in sorted(d['groups'], key=int) for t in d['groups'][g]]
        say(f'M112 export {key}: {len(polys)} generators, variables {len(names)}')
        wt = {n: m112_weight(n) for n in names}
        if key == 'raw_m7':
            print('  variable  D (M120)  P (transported)  reading')
            for n in names:
                print(f'  {n:8s}  {wt[n][0]:8d}  {wt[n][1]:15d}  {wt[n][2]}')
        dW = [wt[n][0] for n in names]
        pW = [wt[n][1] for n in names]
        for lab, w, hw in (('D, kappa weight 1 (M120)', dW, 1), ('P, eps weight 2', pW, 2)):
            rows = [homogenise(t, w, hw) for t in polys]
            par = all(x[2] for x in rows)
            print(f'  {lab}: degrees {[x[0] for x in rows]}')
            print(f'      largest homogeniser exponent {[x[1] for x in rows]}; all defects divisible by {hw}: {par}')
            if lab.startswith('P'):
                ok_all &= par
        # per group: P degree vs 2 x D degree
        r = lattice_rank(polys, len(names))
        print(f'  term-difference lattice of the chart generators: rank {r} of {len(names)}')
        ok_all &= r == len(names)
        diff = {n: wt[n][1] - wt[n][0] for n in names}
        print(f'  P - D (eps = kappa^2; parameters 0): '
              f'{ {t: [diff[n] for n in names if n[0] == t and n not in ("a", "b", "g")] for t in "ribt"} }'
              f'; parameters {[diff[n] for n in names if n in ("a", "b", "g")]}')
        print('      ' + ('ZERO: the two scalings agree' if not any(diff.values())
                          else 'NON-ZERO: the scalings differ on the jets'))
        # the map Phi: (w, p, kappa) -> (kappa^(P-D) w, p, kappa^2) sends P^ to kappa^(Ptop-Dtop) D^ when P >= D
        print(f'      variables with P < D (Phi not polynomial there): {[n for n in names if diff[n] < 0]}')
    print('ALL CHECKS AS STATED' if ok_all else 'SOME CHECK FAILED')
    return 0 if ok_all else 3


if __name__ == '__main__':
    sys.exit(main())
