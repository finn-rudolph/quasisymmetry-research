"""Referee check of X324's BaseCheck fields (NL1b §8, FifthBase.lean) with an independent engine.

The 17 fields per speed assert, on the conic arc, that the Lean lists `input_<name>` of atoms
(i, p, e, fac) sum to the homogeneous part [P]_m of the actual Lean objects
(shape d 4).N/.L/.T at degrees 1..4, q(Sβ) at 5, S G_* at 5, S at 4, R(Sβ) at 4, S J_* at 4.
Here an atom means z^i k^p b^e fac(y), z^i <-> u^(m-i) v^i, b = -η = k Dk/ω.

The independent side is the X313 referee's swarm/X313/review/disk.py (scaled Frenet frame,
(x,y,t) with N = x/k, L = k y, T = t), which uses none of the lane's or the brief's code.
Lean's recursion was compared with disk.py's by reading both (REVIEW.md).
The lane's lists are parsed from the generated Lean text itself (FifthForms*, FifthCatalog*).

usage: swarm/sw run X324 -u swarm/X324/review/base_check.py <scratch dir with FifthForms1.lean ...>
"""
import re, sys, traceback, hashlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X313' / 'review'))
import disk  # noqa: E402
from flint import fmpq as Q  # noqa: E402

CHART = ('A Ai om omi I2 V U I4 pp pp2 j2 b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 '
         'g50 g41 g32 g23 g14 g05 I6 j4 pp4 a2 b2 a4 b4').split()
FIELDS = ['qSB3', 'SG5', 'S4', 'RSB4', 'SJ4'] + [f'V{m}_{c}' for m in (4, 3, 2, 1) for c in 'NLt']
DEG = dict(qSB3=5, SG5=5, S4=4, RSB4=4, SJ4=4)


def parse_int(tok):
    m = re.fullmatch(r'Int\.ofNat \(nat_lit (\d+)\)', tok.strip())
    if m:
        return int(m[1])
    m = re.fullmatch(r'Int\.negSucc \(nat_lit (\d+)\)', tok.strip())
    assert m, tok
    return -int(m[1]) - 1


def parse_factors(text):
    facs = {}
    for name, den, body in re.findall(r'^def (fac\d+) : Factor := ⟨(\d+), \[(.*)\]⟩$', text, re.M):
        terms = []
        if body.strip():
            for c, code in re.findall(r'\((Int\.(?:ofNat|negSucc) \(nat_lit \d+\)), nat_lit (\d+)\)', body):
                terms.append((parse_int(c), int(code)))
            assert len(terms) == body.count('nat_lit') // 2, name
        facs[name] = (int(den), terms)
    return facs


def parse_inputs(text):
    out = {}
    for name, body in re.findall(r'^def input_(\w+) : List Atom :=\n  \[(.*)\]$', text, re.M):
        atoms = []
        if body.strip():
            for i, p, e, f in re.findall(r'⟨(\d+),(-?\d+),(\d+),(fac\d+)⟩', body):
                atoms.append((int(i), int(p), int(e), f))
            assert len(atoms) == body.count('⟨'), name
        out[name] = atoms
    return out


V = disk.var
zero, one = disk.zero, disk.one


def factor_poly(fac):
    den, terms = fac
    out = zero
    for c, code in terms:
        mono = one * Q(c)
        i = 0
        while code:
            ex = code % 256
            code //= 256
            if ex:
                name = CHART[i]
                assert name != 'pp4', 'pp4 occurs in a lower table'
                mono *= V[name] ** ex
            i += 1
        out += mono
    return out * Q(1, den)


def kpow(p):
    assert p % 2 == 0, p
    return V['K'] ** (p // 2) if p >= 0 else V['Ki'] ** (-p // 2)


def table(atoms, facs, m, shift):
    """Sum of the atoms with z^i -> u^(m-i) v^i and k^p -> k^(p+shift) (must be even)."""
    out = zero
    for i, p, e, f in atoms:
        assert 0 <= i <= m and e in (0, 1)
        out += factor_poly(facs[f]) * kpow(p + shift) * V['b'] ** e * V['u'] ** (m - i) * V['v'] ** i
    return disk.normal(out)


def check(a, scratch):
    text = ''.join((scratch / f).read_text() for f in (f'FifthCatalog{a}.lean', f'FifthForms{a}.lean'))
    facs = parse_factors(text)
    inputs = parse_inputs(text)
    fr = disk.Frenet(a)
    for m in (2, 3, 4):
        fr.solve(m)
    R = disk.R
    want = dict(qSB3=disk.normal(disk.q * fr.sb[3]), SG5=fr.sg[5], S4=fr.S[4],
                RSB4=disk.normal(R(fr.sb[4])), SJ4=fr.sj[4])
    shifts = dict(N=1, L=-1, t=0)
    for m in (1, 2, 3, 4):
        for j, c in enumerate('NLt'):
            want[f'V{m}_{c}'] = fr.shape[m][j]
    bad = 0
    for name in FIELDS:
        m = DEG.get(name) or int(name[1])
        shift = shifts[name[-1]] if name.startswith('V') else 0
        got = table(inputs[name], facs, m, shift)
        diff = disk.normal(got - want[name])
        ok = diff == 0
        bad += not ok
        print(f'  type {a} {name:5s} degree {m} atoms {len(inputs[name]):4d} terms {len(want[name]):5d}',
              'agree' if ok else f'DIFFER ({len(diff)} terms)')
        # negative control: dropping any single atom must break the equality
        for j in range(len(inputs[name])):
            assert disk.normal(table(inputs[name][:j] + inputs[name][j+1:], facs, m, shift) - want[name]) != 0, \
                (name, j, 'atom is redundant: control failed')
    upper = [n for n in ('g50', 'g41', 'g32', 'g23', 'g14', 'g05', 'I6', 'j4', 'a2', 'b2', 'a4', 'b4')
             if any(want[f].derivative(disk.names.index(n)) for f in FIELDS)]
    print(f'  type {a}: upper constants present in the 17 fields:', ' '.join(upper))
    return bad


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    scratch = Path(sys.argv[1])
    for a in (1, 2):
        for f in (f'FifthCatalog{a}.lean', f'FifthForms{a}.lean'):
            print(f, hashlib.sha256((scratch / f).read_bytes()).hexdigest())
    bad = sum(check(a, scratch) for a in (1, 2))
    if bad:
        print(f'FAIL. {bad} fields differ.')
        sys.exit(1)
    print('PASS. All 34 BaseCheck fields equal the independent disk.py shapes and sources (b03 = 0). Control: removing any one atom breaks its field.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
