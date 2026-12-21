"""X313's sparse adjoint for the regular full-speed L test (argument L, default) or the half-speed B
test (argument B), as kernel data for 19π. From M279 (branch M279 at cabacb1), harvested by M330: the
target `Lreg` (`Breg`) is not written here; it is the one of QS/Data/FullSpeedTestConvert
(HalfSpeedTestConvert), which this generator reads and checks.

From the repository root, after gen/projected_convert.py (L) or gen/projected_half_convert.py (B):
  PYTHONDONTWRITEBYTECODE=1 swarm/sw run M330 -u lean-pressure/gen/projected_eval.py L
  PYTHONDONTWRITEBYTECODE=1 swarm/sw run M330 -u lean-pressure/gen/projected_eval.py B

Uses swarm/X313/projection.py (stencil, Project) and swarm/X312 (Regular): the lower data after the
lower pivots (full speed: ten early and six later, the r₃ and r₄ poles dropped; half speed: nine and
seven including U), with the upper inputs erased, as in X313 certificates.py `lower(a)`. Every grouped
product that reaches a slot of the test is recorded.
Writes lean-pressure/QS/Data/ConicFifthSlotsFull.lean (L) or ConicFifthSlotsHalf.lean (B), with two kinds
of kernel checks:

  slot s:   ∑_t c_t · x_{t,1} ⋯ x_{t,r} = S_s          (r ≤ 3)
  contract: ∑_s w_s · S_s = D · L_reg

both modulo A·A⁻¹ = ω·ω⁻¹ = 1. The x are slot coefficients [v^i K^k b^e] (profile polynomials) of the
lower shapes, velocities, sources and disk derivatives; c_t ∈ {±1, ±2A} comes from b² = 2AK − K² − 1;
w_s is the stencil weight of slot s (a polynomial in A, ω, I). All are scaled to integers.
"""
from pathlib import Path
import hashlib
import itertools
import math
import re
import sys
import traceback
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'swarm/X313'))
sys.path.insert(0, str(ROOT / 'swarm/X312'))
from projection import Project, Regular, io, redirect_stdout  # noqa: E402

FIRST = ['A', 'Ai', 'om', 'omi']   # variables 0..3: the two unit pairs reduced by redP
# test name, speed a, output module, namespace, target name
# test, speed, module, namespace, target, the module and namespace of the target, title
SPECS = {'L': ('L', 1, 'ConicFifthSlotsFull', 'ConicFifthSlots.Full', 'Lreg', 'FullSpeedTestConvert', 'FullSpeed',
               'regular full-speed L'),
         'B': ('B', 2, 'ConicFifthSlotsHalf', 'ConicFifthSlots.Half', 'Breg', 'HalfSpeedTestConvert', 'HalfSpeed',
               'half-speed B')}
TEST, SPEED, MODULE, NS, TARGET, TMOD, TNS, TITLE = SPECS[sys.argv[1] if len(sys.argv) > 1 else 'L']
OUT = ROOT / f'lean-pressure/QS/Data/{MODULE}.lean'
TFILE = ROOT / f'lean-pressure/QS/Data/{TMOD}.lean'


def lower():
    p = Regular(SPEED)
    for k in p.source:
        if k.startswith('g') or k in ('I6', 'j4', 'a2', 'b2', 'a4', 'b4'):
            p.source[k] = p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    return p


class Record(Project):
    """Project, recording each product that reaches an L slot."""
    def __init__(self, p):
        super().__init__(p)
        self.rec = []                    # (slot, c, factors): c · ∏ factors enters the slot
        self.grouped = 0

    def product(self, h, factors, sign=1):
        p = self.p
        one = p.one
        WL = self.weights[TEST]
        for entries in itertools.product(*(self.split(f) for f in factors)):
            i, k, e = map(sum, zip(*(t[0] for t in entries)))
            assert e <= 3
            targets = [(k, one)] if e < 2 else [(k, -one), (k + 1, 2 * p.A), (k + 2, -one)]
            xs = [x for _, x in entries]
            hit = False
            for j, c in targets:
                key = h, i, j, e % 2
                if key in WL:
                    self.rec.append((key, sign * c, xs))
                    hit = True
            self.grouped += hit
        super().product(h, factors, sign)  # the reference contraction, unchanged


def reference():
    p = lower()
    p.forward(4)
    t = Project(p)
    t.sources(False)
    t.shapes(False)
    return t.contract()[TEST]


def collect():
    p = lower()
    p.forward(4)
    t = Record(p)
    t.sources(False)
    t.shapes(False)
    L = t.contract()[TEST]
    assert L == reference()
    WL = t.weights[TEST]
    slots = defaultdict(list)
    for key, c, xs in t.rec:
        slots[key].append((c, xs))
    value = {}
    for key, items in slots.items():
        acc = p.O
        for c, xs in items:
            z = c
            for x in xs:
                z *= x
            acc += z
        value[key] = p.reduce(acc)
    # The contraction from the recorded slots equals X313's evaluation.
    assert p.reduce(sum((WL[k] * v for k, v in value.items()), p.O)) == L
    return p, t, WL, slots, value, L


def main():
    p, t, WL, slots, value, L = collect()
    names = list(p.names)
    used = set()

    def note(f):
        for mon in f.to_dict():
            used.update(n for n, z in zip(names, mon) if z)
    for key, items in slots.items():
        note(WL[key])
        note(value[key])
        for c, xs in items:
            for f in [c] + xs:
                note(f)
    note(L)
    assert not used & {'B', 'K', 'Ki', 'u', 'v'}
    order = FIRST + sorted(used - set(FIRST))
    pos = {n: names.index(n) for n in order}

    def ints(f):
        """(den, terms) with f = terms / den, integer terms sorted by code."""
        d = f.to_dict()
        den = math.lcm(*(int(c.q) for c in d.values())) if d else 1
        terms = []
        for mon, c in d.items():
            m = 0
            for j, n in enumerate(order):
                z = mon[pos[n]]
                assert 0 <= z < 64
                m += z * 256 ** j
            terms.append((m, int(c.p) * (den // int(c.q))))
        return den, sorted(terms)

    factor_id, factors = {}, []

    def fid(x):
        key = str(x)
        if key not in factor_id:
            factor_id[key] = len(factors)
            factors.append(ints(x))
        return factor_id[key]

    keys = sorted(slots)
    slot_data = []          # (key, Ds, Ss terms, [(c terms scaled, ids)])
    nonzero = 0
    for key in keys:
        rows = []
        for c, xs in slots[key]:
            ids = [fid(x) for x in xs]
            dc, tc = ints(c)
            rows.append((dc * math.prod(factors[i][0] for i in ids), tc, ids))
        dv, tv = ints(value[key])
        Ds = math.lcm(dv, *(r[0] for r in rows))
        scaled = [([(m, z * (Ds // den)) for m, z in tc], ids) for den, tc, ids in rows]
        slot_data.append((key, Ds, [(m, z * (Ds // dv)) for m, z in tv], scaled))
        nonzero += bool(value[key])
    # Contraction: ∑_s (w_s / Ds) · (Ds S_s) = L, scaled by D.
    wts = []
    for key, Ds, _, _ in slot_data:
        dw, tw = ints(WL[key])
        wts.append((dw * Ds, tw))
    dL, tL = ints(L)
    D = math.lcm(dL, *(d for d, _ in wts))
    wts = [[(m, z * (D // d)) for m, z in tw] for d, tw in wts]
    target = [(m, z * (D // dL)) for m, z in tL]
    for poly in wts + [f for _, f in factors] + [target] + [s for _, _, s, _ in slot_data]:
        for m, z in poly:
            assert m < 2 ** 64 and (abs(z) < 2 ** 64 or abs(z) % 2 ** 64)
    nprod = sum(len(s[3]) for s in slot_data)
    print('slots', len(slot_data), 'nonzero', nonzero, 'slot terms', sum(len(s[2]) for s in slot_data),
          'products', nprod, 'grouped products', t.grouped, 'distinct factors', len(factors),
          'factor terms', sum(len(f) for _, f in factors), 'target terms', len(target),
          'D bits', D.bit_length())
    print('variables', order)

    def lit(c):
        return f'Int.ofNat (nat_lit {c})' if c >= 0 else f'Int.negSucc (nat_lit {-c - 1})'

    def lean_poly(terms):
        return '[' + ', '.join(f'({lit(c)}, nat_lit {m})' for m, c in terms) + ']'

    # The target is the conversion's `Lreg` (`Breg`), written by its own generator.
    m = re.search(rf'^def {TARGET} : CPoly := (\[.*\])$', TFILE.read_text(), re.M)
    have = sorted((int(code), int(c) if s == 'ofNat' else -int(c) - 1)
                  for s, c, code in re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)', m.group(1)))
    assert have == target, f'{TARGET} of {TMOD} is not D · {TEST}'
    print(f'target = {TNS}.{TARGET} of {TMOD}')
    out = ['module', '', 'public import QS.Lib.CertProducts', f'public import QS.Data.{TMOD}', '',
           '/-! Generated by gen/projected_eval.py. X313 evaluation.md, for 19π: the sparse',
           f'adjoint of 19π for the {TITLE} test, slot by slot. `fac i` are slot coefficients',
           '[v^i K^k b^e] of the lower shapes, velocities, sources and disk derivatives after the lower',
           f'pivots. `slot j` is the scaled value of the j-th {TEST} slot, `prodsj` its products (first factor',
           'the b²-reduction constant), `wt j` its stencil weight. `checkj`: the products of slot j sum to',
           f'`slot j`. `contract`: the weighted slots sum to D · {TEST}, i.e. to `{TNS}.{TARGET}` of `{TMOD}`.',
           'Both modulo A·A⁻¹ = ω·ω⁻¹ = 1.',
           'Variables: ' + ', '.join(f'{n} = x {j}' for j, n in enumerate(order)) +
           '; digit j of a code is the exponent of x j.',
           'Slots (h, i, k, e), h ∈ T X d f: ' + ' '.join(
               f'{j}:{k[0]}{int(k[1])}{int(k[2]):+d}{int(k[3])}' for j, (k, _, _, _) in enumerate(slot_data)) + '. -/',
           '', '@[expose] public section', '',
           f'namespace QS.{NS}', '', 'open QS.Cert QS.Products', '', '-- Generated tables: the linters check nothing here and cost seconds on large files (M330).', 'set_option linter.all false', '', 'noncomputable section', '',
           f'def D : ℕ := nat_lit {D}', '']
    for j, (_, f) in enumerate(factors):
        out.append(f'def fac{j} : CPoly := {lean_poly(f)}')
    out += ['']
    for j, (key, Ds, sv, rows) in enumerate(slot_data):
        out.append(f'def slot{j} : CPoly := {lean_poly(sv)}')
        out.append(f'def wt{j} : CPoly := {lean_poly(wts[j])}')
        items = ['[' + ', '.join([lean_poly(tc)] + [f'fac{i}' for i in ids]) + ']' for tc, ids in rows]
        out.append(f'def prods{j} : List (List CPoly) := [\n  ' + ',\n  '.join(items) + ']')
        out += [f'theorem check{j} : checkProducts prods{j} slot{j} = true := by', '  decide +kernel', '']
    pairs = ', '.join(f'[wt{j}, slot{j}]' for j in range(len(slot_data)))
    out += [f'def contraction : List (List CPoly) := [{pairs}]', '',
            f'theorem contract : checkProducts contraction {TNS}.{TARGET} = true := by', '  decide +kernel', '',
            'end', '', f'end QS.{NS}', '']
    OUT.write_text('\n'.join(out))
    data = OUT.read_bytes()
    print('bytes', len(data), 'sha256', hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('Run with assertions enabled')
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
